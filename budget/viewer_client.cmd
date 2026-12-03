@echo off
if not defined BUDGET_PYTHON set "BUDGET_PYTHON=python"
"%BUDGET_PYTHON%" "%~dp0viewer_client.py" %*
