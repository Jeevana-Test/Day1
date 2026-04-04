import os
import subprocess
import sys
import time

import pytest


@pytest.fixture(scope="session", autouse=True)
def start_server():
    # Clean up leftover test.db from a failed previous run
    for _ in range(3):
        try:
            if os.path.exists("test.db"):
                os.remove("test.db")
            break
        except PermissionError:
            time.sleep(0.5)
    env = os.environ.copy()
    env["DATABASE_URL"] = "sqlite:///./test.db"
    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "app.main:app",
            "--host",
            "127.0.0.1",
            "--port",
            "8000",
        ],
        env=env,
    )
    time.sleep(3)
    yield
    proc.terminate()
    proc.wait()
    for _ in range(5):
        try:
            if os.path.exists("test.db"):
                os.remove("test.db")
            break
        except PermissionError:
            time.sleep(0.5)


@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"
