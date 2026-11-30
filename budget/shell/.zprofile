# A login shell on macOS puts the system folders in front of PATH (/etc/zprofile, path_helper), so `python3` would
# be another Python, one without BrickAgent. Put the task's commands and its Python back in front.
export PATH="$BUDGET_PATH:$PATH"
