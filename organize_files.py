"""Sort files in a folder into subfolders by extension. Previews unless --apply is set."""
import argparse
from pathlib import Path


def plan_moves(folder):
    """Return (source, destination) pairs without touching anything."""
    folder = Path(folder)
    moves = []
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.name.startswith("."):
            continue
        group = path.suffix.lower().lstrip(".") or "no_extension"
        moves.append((path, folder / group / path.name))
    return moves


def apply_moves(moves):
    """Move files, skipping any that would overwrite an existing file."""
    moved = 0
    for source, destination in moves:
        if destination.exists() or (destination.parent.exists() and not destination.parent.is_dir()):
            print(f"SKIP (name clash): {source.name}")
            continue
        destination.parent.mkdir(exist_ok=True)
        source.rename(destination)
        moved += 1
    return moved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder")
    parser.add_argument("--apply", action="store_true", help="actually move the files")
    args = parser.parse_args()

    moves = plan_moves(args.folder)
    for source, destination in moves:
        print(f"{source.name} -> {destination.parent.name}/")
    if args.apply:
        print(f"Moved {apply_moves(moves)} file(s).")
    else:
        print("Preview only. Add --apply to move.")


if __name__ == "__main__":
    main()
