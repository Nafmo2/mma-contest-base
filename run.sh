#!/bin/bash
usage() {
  cat <<EOF
Usage: $0 [オプション] <問題ディレクトリ名>

rime, ss-manager, yukicoder-md を一括で行うスクリプトです．
プロジェクトルートディレクトリでの使用を想定しています．

オプション:
  -h, --help    このヘルプメッセージを表示して終了します。

EOF
}

case "$1" in
  -h|--help)
    usage
    exit 0 # ヘルプの要求は「正常終了」
    ;;
esac

if [ $# -ne 1 ]; then
  echo "Usage: $0 <problem_dir>" >&2
  echo "Example: $0 a-plus-b" >&2
  echo "Note: $0 --help でヘルプを表示します．" >&2
  echo "Note: プロジェクトルートディレクトリでの使用を想定しています．" >&2
  exit 1
fi

rime clean
ss-manager run --keep-going -c $1
rime test --keep_going --precise --jobs 4 $1
ss-manager run --keep-going $1 -o md
if [ -e $1/ss-out/$1.md ]; then
  echo "$1/ss-out/$1.md をhtmlに変換します．"
  yukicoder-md -i $1/ss-out/$1.md -o $1/ss-out/$1.html
else
  echo "$1/ss-out/$1.md が存在しません．" 
fi
