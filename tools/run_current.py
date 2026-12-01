"""根据当前文件所在的练习区选择运行方式。"""

import subprocess
import sys
from pathlib import Path


root = Path(__file__).resolve().parents[1]
if len(sys.argv) != 2:
    print("请先打开当前题目的 Python 文件。")
    sys.exit(2)
file = Path(sys.argv[1]).resolve()
if file.suffix != ".py":
    print("请先切换到当前题目的 Python 代码编辑区，再按 Ctrl+Shift+B。")
    sys.exit(2)
if file.is_relative_to(root / "acm"):
    script = "run_acm.py"
elif file.is_relative_to(root / "problems"):
    script = "run_examples.py"
else:
    print("请在 acm 或 problems 目录中打开要练习的 Python 文件。")
    sys.exit(2)
sys.exit(subprocess.call([sys.executable, "-B", "-X", "utf8", str(root / "tools" / script), str(file)]))
