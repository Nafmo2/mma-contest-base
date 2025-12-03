import os
import re
import shutil
import subprocess
import warnings
from pathlib import Path
from bs4 import BeautifulSoup
from lib.exceptions import SpaceError, StructureOfStatementError, TitleTagError


# HTML だけで作った人 用にコピーする関数
def no_md_statement():
    statement_paths = [root for root, dirs, _, in os.walk(".") if "statement" in dirs]
    if statement_paths:
        statement_paths = list(map(Path, statement_paths))
        for path in statement_paths:
            statement_dir = path / "statement"
            if not statement_dir.exists():
                continue
            for file in statement_dir.iterdir():
                if not file.is_file() or file.suffix != ".html":
                    continue
                print(f'[INFO] COPY: {file} to {path / "ss-out" / file.name}')
                os.makedirs(path / "ss-out", exist_ok=True)
                shutil.copy(file, path / "ss-out" / file.name)

# yukicoder_md をキックする．
def run_yukicoder_md():
    paths = [root for root, dirs, _, in os.walk(".") if "ss-out" in dirs]
    paths = list(map(Path, paths))

    if not paths:
        warnings.warn("ss-out ディレクトリがまだ作成されていません")
        return

    for path in paths:
        ss_out_dir = path / "ss-out"
        for file in ss_out_dir.iterdir():
            if not file.is_file() or file.suffix != ".md":
                continue
            print(f'[INFO] RUN: yukicoder-md {file}')
            result = subprocess.run(
                ["yukicoder-md", "-i", str(file), "-o", str(file.with_suffix('.html'))],
                capture_output=True,
                text=True,
            )
            print(result.stdout)
            print(result.stderr)


def main():
    no_md_statement()
    run_yukicoder_md()


if __name__ == "__main__":
    main()
