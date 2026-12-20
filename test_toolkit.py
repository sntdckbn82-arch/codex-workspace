"""Local smoke tests. Run without Python optimization."""
from pathlib import Path
import tempfile

if not __debug__:
    raise SystemExit("Run without -O")


def reject(kind, fn, *args):
    try:
        fn(*args)
    except kind:
        return
    raise AssertionError("Expected rejection")


def run(root):
    from init_workspace import create, LAYOUTS
    for lang, names in LAYOUTS.items():
        folder = root / lang
        create(folder, lang)
        assert {x.name for x in folder.iterdir()} == set(names)
        assert (folder / names[0] / "entry.md").is_file()
        assert (folder / names[-1] / "restore.md").is_file()
        reject(FileExistsError, create, folder, lang)
        print("PASS  Layout and overwrite guard: " + lang)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        run(Path(temp))
