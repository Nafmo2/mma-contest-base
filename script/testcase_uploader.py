import os
import time
from pathlib import Path
import requests


def upload_file(filepath: Path, token: str):
    try:
        with open(filepath / 'problem_id', 'r') as f:
            problem_id = f.read().strip()
    except FileNotFoundError:
        print(f"problem_id file not found in {filepath}")
        return
    testcase_dir = filepath / 'rime-out' / 'atcoder'
    if not testcase_dir.exists():
        print(f"Testcase directory not found: {testcase_dir}")
        return
    

    base_url = f'https://yukicoder.me/api/v1/problems/{problem_id}/file/'
    headers = {
        'accept': '*/*',
        'Authorization': f'Bearer {token}',
    }
    input_filename =  [f.name for f in (testcase_dir / 'in').iterdir() if f.is_file()]
    output_filename = [f.name for f in (testcase_dir / 'out').iterdir() if f.is_file()]
    input_files =  [('newfiles', open(testcase_dir / 'in' / name, 'rb'))  for name in input_filename]
    output_files = [('newfiles', open(testcase_dir / 'out' / name, 'rb')) for name in output_filename]
    print(f"[INFO] Uploading testcases for problem {problem_id} from {filepath}")
    response = requests.post(
        base_url+'in',
        headers=headers,
        files=input_files,
    )
    if response.status_code == 200:
        print(f"Uploaded input files for problem {problem_id} from {filepath}")
    else:
        print(f"Failed to upload input files for problem {problem_id} from {filepath}: {response.status_code}, {response.text}")
    
    time.sleep(3)  # To avoid hitting rate limits

    response = requests.post(
        base_url+'out',
        headers=headers,
        files=output_files,
    )
    if response.status_code == 200:
        print(f"Uploaded output files for problem {problem_id} from {filepath}")
    else:
        print(f"Failed to upload output files for problem {problem_id} from {filepath}: {response.status_code}, {response.text}")

def find_prob_dirs(start_path: Path):
    current_path = start_path
    dirs = [d for d in current_path.iterdir() if d.is_dir() and (d / 'rime-out').exists()]
    return dirs

def main():
    prob_dirs = find_prob_dirs(Path('.'))
    token = os.getenv('YUKICODER_API_TOKEN')
    for d in prob_dirs:
        upload_file(d, token)

if __name__ == "__main__":
    main()