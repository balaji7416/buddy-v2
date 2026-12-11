import subprocess
from pathlib import Path

import psutil


def open_application(path: Path, args: list[str]) -> dict:
    subprocess.Popen(
        [str(path), *args],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    return {"message": "application opened."}


def close_application(path: Path, timeout=3) -> dict:
    path = path.resolve()
    install_dir = path.parent

    terminated = []
    failed = []

    for proc in psutil.process_iter(["pid", "exe"]):
        try:
            executable = proc.info["exe"]

            if not executable:
                continue

            process_path = Path(executable).resolve()

            try:
                process_path.relative_to(install_dir)
            except ValueError:
                continue

            proc.terminate()
            terminated.append(proc.pid)

        except (psutil.NoSuchProcess, psutil.ZombieProcess):
            continue
        except psutil.AccessDenied:
            failed.append(proc.pid)
        except (OSError, RuntimeError):
            continue

    if not terminated and not failed:
        return {
            "status": "not_running",
            "message": "Application is not running.",
        }

    if not terminated:
        return {
            "status": "failed",
            "message": "Count not terminate application processes.",
            "failed_pids": failed,
        }

    return {
        "status": "termination_requested",
        "message": "Termination requested for application processes.",
        "terminated_pids": terminated,
        "failed_pids": failed,
    }
