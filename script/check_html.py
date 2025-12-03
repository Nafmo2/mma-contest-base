import os
import re
import shutil
import warnings
from pathlib import Path
from bs4 import BeautifulSoup
from lib.exceptions import TitleTagError, StructureOfStatementError, SpaceError


def structure_check(soup):
    subtitle = soup.find_all("h4")
    labels = list(map(lambda x: x.extract().getText(), subtitle))
    if labels[:4] == ["問題文", "制約", "入力", "出力"]:
        sample_headers = soup.find_all("h5")
        try:
            sample_nums = list(map(lambda x: int(x.extract().getText()[4:]), sample_headers))
        except ValueError:
            raise StructureOfStatementError(msg="サンプル1, サンプル2, ... の形式であるべきです")

        i = 0
        samples = soup.find_all("h6")
        sample_labels = list(map(lambda x: x.extract().getText(), samples))

        while i < len(sample_labels):
            if sample_labels[i] != f"入力":
                raise StructureOfStatementError(msg="入出力例の見出しは「入力」「出力」が交互に並ぶべきです")
            if i + 1 >= len(sample_labels) or sample_labels[i + 1] != f"出力":
                raise StructureOfStatementError(msg="入出力例の見出しは「入力」「出力」が交互に並ぶべきです")

            i += 2
    elif labels[:5] != ["ストーリー", "問題", "制約", "入力", "出力"]:
        i = 5
        while i < len(labels):
            if labels[i] != f"入力例{(i - 2) // 2}":
                raise StructureOfStatementError()
            if labels[i + 1] != f"出力例{(i - 2) // 2}":
                raise StructureOfStatementError()

            i += 2
    else:
        raise StructureOfStatementError()


def space_check(soup):
    new_statements = []
    for lines in soup.find_all(["p", "li"]):
        for line in str(lines).splitlines():
            parts = line.split('$')
            new_parts = []
            for i, part in enumerate(parts):
                if i != len(parts) - 1:
                    if i % 2 == 0:
                        part += '\\('
                    else:
                        part += '\\)'
                new_parts.append(part)
            new_statements.append(''.join(new_parts))
    
    # 前後に空白を開けるべき
    fwd = r"(?<!<p>)(?<!<li>)(?<!。)(?<!、)(?<!・)(?<! )"
    bwd = r"(?! )(?!</p>)(?!</li>)(?!,)"
    mid = r"(<code>.*</code>|\\\(.*\\\))"
    exp = re.compile(f"({fwd}{mid}|{mid}{bwd})")
    for s in new_statements:
        res = exp.findall(s)
        if res:
            msg = r"\( \) や <code> </code> の前後には空白を入れるべきです"
            msg += f"\n{res} "
            raise SpaceError(msg)

    # ただし、文頭や文末などは空白を開けるべきでない
    fwd = r"(<p>|<li>|。|、|・) "
    bwd = r" (</p>|</li>)"
    mid = r"(<code>.*</code>|\\\(.*\\\))"
    exp = re.compile(f"({fwd}{mid}|{mid}{bwd})")
    for s in new_statements:
        res = exp.findall(s)
        if res:
            msg = f"\n{res}"
            err = r"\( \) や <code> </code> は文頭や文末などの前後に空白を開けるべきではありません"
            raise SpaceError(err + msg)


def main():
    paths = [root for root, dirs, _, in os.walk('.') if 'ss-out' in dirs]
    paths = list(map(Path, paths))

    if not paths:
        warnings.warn('ss-out ディレクトリがまだ作成されていません')
        return

    for path in paths :
        dir = path / 'ss-out'
        for file in dir.iterdir():
            if not file.is_file() or file.suffix != '.html':
                continue
            print(f"[INFO] CHECK: {file}")
            with open(file) as f:
                soup = BeautifulSoup(f, 'html.parser')
                print('[INFO] CHECK: structure')
                structure_check(soup)
                print('[INFO] OK')
                print('[INFO] CHECK: space')
                space_check(soup)
                print('[INFO] OK')


if __name__ == '__main__':
    main()
