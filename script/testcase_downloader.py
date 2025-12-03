import os
import time
from pathlib import Path
import requests


def download_testcases(filepath: Path, token: str):
    try:
        with open(filepath / "problem_id", "r") as f:
            problem_id = f.read().strip()
    except FileNotFoundError:
        print(f"problem_id file not found in {filepath}")
        return

    base_url = f"https://yukicoder.me/api/v1/problems/{problem_id}/file/"
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {token}",
    }
    response = requests.get(base_url + "in", headers=headers)
    if response.status_code != 200:
        print(
            f"Failed to fetch input files for problem {problem_id} from {filepath}: {response.status_code}, {response.text}"
        )
        return
    input_files = response.json()
    testcase_dir = filepath / "tests"
    testcase_dir.mkdir(exist_ok=True, parents=True)
    for filename in input_files:
        file_response = requests.get(
            base_url + "in/" + filename, headers=headers
        )
        if file_response.status_code == 200:
            with open((testcase_dir / filename).with_suffix(".in"), "w") as f:
                f.write(file_response.text)
            print(f"Downloaded input file {filename} for problem {problem_id}")
        else:
            print(
                f"Failed to download input file {filename} for problem {problem_id}: {file_response.status_code}, {file_response.text}"
            )
        time.sleep(3)  # To avoid hitting rate limits



def find_prob_dirs(start_path: Path):
    current_path = start_path
    dirs = [
        d for d in current_path.iterdir() if d.is_dir() and (d / "problem_id").exists()
    ]
    return dirs


def main():
    prob_dirs = find_prob_dirs(Path("."))
    token = os.getenv("YUKICODER_API_TOKEN")
    for d in prob_dirs:
        download_testcases(d, token)


if __name__ == "__main__":
    main()
