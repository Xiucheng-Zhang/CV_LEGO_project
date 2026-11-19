"""Summarize saved eval_gemini JSON records offline, without rescoring answers."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import sys


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"Nonfinite JSON value: {value}")


def validate_record(record):
    if not isinstance(record, dict):
        raise ValueError("Record must be a JSON object")
    for key in ("model", "condition"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            raise ValueError(f"'{key}' must be a nonempty string")
    if type(record.get("run")) is not int or record["run"] < 0:
        raise ValueError("'run' must be a nonnegative integer")
    scores, answers = record.get("scores"), record.get("answers")
    if not isinstance(scores, dict) or not scores or any(not q.strip() for q in scores):
        raise ValueError("'scores' must be a nonempty object with nonempty question IDs")
    if not isinstance(answers, dict) or set(answers) != set(scores):
        raise ValueError("'answers' and 'scores' must have the same question IDs")
    for question, score in scores.items():
        if type(score) not in (int, float) or not 0 <= score <= 1 or not math.isfinite(score):
            raise ValueError(f"Score for {question!r} must be a finite number in [0, 1]")
    seconds = record.get("seconds")
    if seconds is not None and (type(seconds) not in (int, float)
                                or not 0 <= seconds <= sys.float_info.max):
        raise ValueError("'seconds' must be finite and nonnegative, or null/absent")


def build_report(directory):
    directory = Path(directory)
    if not directory.is_dir():
        raise ValueError(f"Result directory does not exist: {directory}")
    paths = sorted(directory.glob("*.json"))
    if not paths:
        raise ValueError(f"No saved result JSON files in {directory}")
    runs, files, seen, question_ids = [], [], set(), None
    for path in paths:
        try:
            # Parse and hash the same byte snapshot, even if the source later changes.
            raw = path.read_bytes()
            record = json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)
            validate_record(record)
            identity = (record["model"], record["condition"], record["run"])
            if identity in seen:
                raise ValueError(f"Duplicate (model, condition, run): {identity}")
            seen.add(identity)
            ids = set(record["scores"])
            if question_ids is None:
                question_ids = sorted(ids, key=lambda q: (len(q), q))
            elif ids != set(question_ids):
                raise ValueError("Mixed question ID sets; report each question set separately")
            runs.append(dict(source=path.name, model=record["model"], condition=record["condition"],
                             run=record["run"], seconds=record.get("seconds"),
                             answers=record["answers"], scores=record["scores"],
                             score_sum=sum(record["scores"].values()), questions=len(ids)))
            files.append(dict(file=path.name, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest()))
        except (OSError, ValueError) as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
    runs.sort(key=lambda r: (r["model"], r["condition"], r["run"]))
    grouped = {}
    for run in runs:
        grouped.setdefault((run["model"], run["condition"]), []).append(run)
    groups = []
    for (model, condition), members in grouped.items():
        score_sum = sum(r["score_sum"] for r in members)
        denominator = sum(r["questions"] for r in members)
        groups.append(dict(model=model, condition=condition, runs=[r["run"] for r in members],
                           score_sum=score_sum, denominator=denominator,
                           mean_score=score_sum / denominator))
    return dict(question_ids=question_ids, runs=runs, groups=groups, files=files)


def markdown_cell(value):
    return (str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace("\\", "&#92;").replace("|", "&#124;").replace("`", "&#96;")
            .replace("\r", " ").replace("\n", " "))


def summary_markdown(report):
    lines = ["# Saved evaluation results", "",
             f"{len(report['runs'])} records; {len(report['question_ids'])} questions per record.", "",
             "Scores below are copied/aggregated from saved records; answers were not rescored.",
             "Question IDs alone do not establish matching prompts, GT, or model versions.", "",
             "| model | condition | runs | run IDs | score sum / items | mean score |",
             "|---|---|---:|---|---:|---:|"]
    for group in report["groups"]:
        cells = [group["model"], group["condition"], len(group["runs"]),
                 ", ".join(map(str, group["runs"])),
                 f"{group['score_sum']:g} / {group['denominator']}", f"{group['mean_score']:.4f}"]
        lines.append("| " + " | ".join(map(markdown_cell, cells)) + " |")
    lines += ["", "Each mean is the sum of saved scores divided by the number of scored items.",
              "Run counts describe available records, not the number of planned or successful trials.",
              "Single-run groups do not measure variability; missing model/condition groups are omitted.",
              "", "## Source records", "",
              "| file | model | condition | run | score sum / questions |",
              "|---|---|---|---:|---:|"]
    for run in report["runs"]:
        cells = [run["source"], run["model"], run["condition"], run["run"],
                 f"{run['score_sum']:g} / {run['questions']}"]
        lines.append("| " + " | ".join(map(markdown_cell, cells)) + " |")
    return "\n".join(lines) + "\n"


def csv_text(header, rows):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue()


def export_report(report, destination):
    """Require a new directory; never replace a saved evaluator summary or raw record."""
    run_rows, question_rows = [], []
    for run in report["runs"]:
        identity = [run["source"], run["model"], run["condition"], run["run"]]
        run_rows.append(identity + [run["score_sum"], run["questions"],
                                    run["score_sum"] / run["questions"], run["seconds"]])
        for question in report["question_ids"]:
            question_rows.append(identity + [question, json.dumps(run["answers"][question], ensure_ascii=False),
                                             run["scores"][question]])
    manifest = dict(schema_version=1, scope="Hashes identify result JSON bytes read by this report; "
                    "they do not identify original prompts, GT, media, or resolved model versions.",
                    question_ids=report["question_ids"], files=report["files"])
    common = ["source", "model", "condition", "run"]
    outputs = {
        "summary.md": summary_markdown(report),
        "runs.csv": csv_text(common + ["score_sum", "questions", "mean_score", "seconds"], run_rows),
        "questions.csv": csv_text(common + ["question", "answer_json", "score"], question_rows),
        "manifest.json": json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
    }
    destination = Path(destination)
    destination.mkdir()  # No parents or exist_ok: an existing destination is always an error.
    for name, content in outputs.items():
        with (destination / name).open("x", encoding="utf-8", newline="") as stream:
            stream.write(content)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory containing only result records as *.json")
    parser.add_argument("--out", type=Path, help="new report directory (parent must already exist)")
    args = parser.parse_args(argv)
    try:
        report = build_report(args.directory)
        if args.out is not None:
            export_report(report, args.out)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.out is None:
        print(summary_markdown(report), end="")
    else:
        print(f"Exported {len(report['runs'])} records to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
