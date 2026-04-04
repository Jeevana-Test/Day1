import json
from pathlib import Path


def get_failed_testcases(testcases):
    return [tc for tc in testcases if tc.get("status") == "failed"]


if __name__ == "__main__":
    file_path = Path(__file__).with_name("format.json")

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    failed_testcases = get_failed_testcases(data.get("testcases", []))
    print(json.dumps(failed_testcases, indent=2))