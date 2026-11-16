"""Offline download/resume regressions; no LDraw library or API key required."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from lego_omr import fetch_omr


class FetchOMRTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.data = Path(self.tmp.name)
        self.model = {
            "url": "https://library.ldraw.org/media/omr_models/1/example.mpd",
            "file": "mpd/123-1/example.mpd",
            "bytes": 12,
        }
        self.record = {"number": "123-1", "record_id": 1, "models": [self.model]}
        self.payload = b"0 FILE test\n"
        self.model["bytes"] = len(self.payload)
        self.paths = patch.multiple(
            fetch_omr, DATA=str(self.data), MPD_DIR=str(self.data / "mpd"),
            SETS_JSON=str(self.data / "sets.json"),
        )
        self.paths.start()
        self.addCleanup(self.paths.stop)

    def write_model(self, content):
        path = self.data / self.model["file"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path

    def run_main(self, records, *args):
        (self.data / "sets.json").write_text(json.dumps(records))
        with patch("sys.argv", ["fetch_omr.py", "--workers", "1", *args]):
            with contextlib.redirect_stdout(io.StringIO()):
                return fetch_omr.main()

    def test_fresh_clone_downloads_from_cached_index(self):
        with patch.object(fetch_omr, "get", return_value=self.payload) as get:
            self.run_main([self.record])
        self.assertEqual((self.data / self.model["file"]).read_bytes(), self.payload)
        get.assert_called_once_with(self.model["url"], binary=True)

    def test_complete_set_needs_no_network(self):
        path = self.write_model(self.payload)
        with patch.object(fetch_omr, "get") as get:
            self.run_main([self.record])
        get.assert_not_called()
        self.assertEqual(path.read_bytes(), self.payload)

    def test_empty_or_truncated_file_is_restored(self):
        for content in (b"", b"0 F"):
            with self.subTest(content=content):
                path = self.write_model(content)
                with patch.object(fetch_omr, "get", return_value=self.payload) as get:
                    self.run_main([self.record])
                self.assertEqual(path.read_bytes(), self.payload)
                get.assert_called_once_with(self.model["url"], binary=True)

    def test_partial_set_preserves_complete_sibling(self):
        path = self.write_model(self.payload)
        other = dict(self.model, file="mpd/123-1/other.mpd", url=self.model["url"] + "?other")
        record = dict(self.record, models=[self.model, other])
        with patch.object(fetch_omr, "get", return_value=self.payload) as get:
            self.run_main([record])
        get.assert_called_once_with(other["url"], binary=True)
        self.assertEqual(path.read_bytes(), self.payload)
        self.assertEqual((self.data / other["file"]).read_bytes(), self.payload)

    def test_unknown_set_discovers_links_before_downloading(self):
        record = {"number": "123-1", "record_id": 1}
        page = '<a href="' + self.model["url"] + '">model</a>'
        with patch.object(fetch_omr, "get", side_effect=[page, self.payload]) as get:
            result = fetch_omr.fetch_set(record)
        self.assertEqual(get.call_count, 2)
        # Newly discovered paths use the host OS separator; cached JSON may use '/'.
        expected = dict(self.model, file=str(Path(self.model["file"])))
        self.assertEqual(result["models"], [expected])
        self.assertEqual((self.data / self.model["file"]).read_bytes(), self.payload)

    def test_empty_response_is_not_saved_as_completed_download(self):
        with patch.object(fetch_omr, "get", return_value=b""):
            with self.assertRaises(ValueError):
                fetch_omr.fetch_set(self.record)
        self.assertFalse((self.data / self.model["file"]).exists())

    def test_network_failure_preserves_existing_file(self):
        path = self.write_model(b"partial")
        with patch.object(fetch_omr, "get", side_effect=OSError("connection interrupted")):
            with self.assertRaises(OSError):
                fetch_omr.fetch_set(self.record)
        self.assertEqual(path.read_bytes(), b"partial")

    def test_main_reports_failure_and_retry_recovers(self):
        with patch.object(fetch_omr, "get", side_effect=OSError("connection interrupted")):
            self.assertEqual(self.run_main([self.record]), 1)
        saved = json.loads((self.data / "sets.json").read_text())
        self.assertEqual(saved, [self.record])
        with patch.object(fetch_omr, "get", return_value=self.payload):
            self.assertEqual(self.run_main(saved), 0)
        self.assertEqual((self.data / self.model["file"]).read_bytes(), self.payload)

    def test_failed_replace_preserves_existing_file_and_cleans_temp(self):
        path = self.write_model(b"partial")
        with patch.object(fetch_omr, "get", return_value=self.payload):
            with patch.object(fetch_omr.os, "replace", side_effect=OSError("replace failed")):
                with self.assertRaises(OSError):
                    fetch_omr.fetch_set(self.record)
        self.assertEqual(path.read_bytes(), b"partial")
        self.assertEqual(list(path.parent.iterdir()), [path])

    def test_limit_applies_to_sets_needing_downloads(self):
        other = dict(self.record, number="456-1", record_id=2, models=[
            dict(self.model, file="mpd/456-1/example.mpd"),
        ])
        with patch.object(fetch_omr, "get", return_value=self.payload) as get:
            self.run_main([self.record, other], "--limit", "1")
        self.assertEqual(get.call_count, 1)
        self.assertTrue((self.data / self.model["file"]).is_file())
        self.assertFalse((self.data / other["models"][0]["file"]).exists())


if __name__ == "__main__":
    unittest.main()
