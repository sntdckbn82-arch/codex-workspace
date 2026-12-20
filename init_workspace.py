"""Start a new workspace without touching existing projects."""
import argparse
from pathlib import Path
import shutil

LAYOUTS = {"zh": ["当前代码", "工作区", "项目证据", "历史版本"],
           "en": ["source", "drafts", "evidence", "releases"]}


def create(root, lang):
    source = Path(__file__).parent / "templates"
    names = LAYOUTS[lang]
    root.mkdir(exist_ok=False)
    for name in names:
        (root / name).mkdir()
        print(name)
    for index, name in [(0, "entry.md"), (3, "restore.md")]:
        shutil.copyfile(source / name, root / names[index] / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--lang", choices=LAYOUTS, default="zh")
    args = parser.parse_args()
    try:
        create(args.folder, args.lang)
    except OSError:
        raise SystemExit("Choose a fresh folder under an existing writable directory.")
