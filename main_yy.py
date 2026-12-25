"""Start the API and the worker together. Each can also run on its own."""
from pathlib import Path
import subprocess
import sys
import time

from youyou_config import ConfigError, mail_settings, yy_token


def main():
    try:
        yy_token()
        mail_settings()
    except ConfigError as exc:
        raise SystemExit(str(exc)) from None

    from sql_tool.data_operation import init_tables

    # Create the tables before starting either process on a fresh database.
    init_tables()
    children = []
    try:
        for name in ("yy_fast.py", "yy_task.py"):
            script = Path(__file__).resolve().with_name(name)
            children.append(subprocess.Popen([sys.executable, str(script)]))
        while all(process.poll() is None for process in children):
            time.sleep(0.5)
        return next((p.returncode for p in children if p.returncode is not None), 1)
    except KeyboardInterrupt:
        return 130
    finally:
        for process in children:
            if process.poll() is None:
                process.terminate()
            process.wait()


if __name__ == "__main__":
    raise SystemExit(main())
