"""Remove generated documentation artifacts within the repository."""

from __future__ import annotations

from pathlib import Path
import shutil


def remove(path: Path) -> None:
    """Remove a generated file, symlink, or directory if present."""
    if path.is_dir() and not path.is_symlink():
        shutil.rmtree(path)
    elif path.exists() or path.is_symlink():
        path.unlink()


def main() -> int:
    """Remove all generated documentation targets from the repository."""
    root = Path(__file__).resolve().parents[2]
    targets = (
        root / ".sources",
        root / ".build",
        root / ".site",
        root / "content/lua/reference",
        root / "content/widget-store/catalog.md",
        root / "content/widget-store/packages",
    )

    # Validate all parents first. A symlink at the final component is safe to unlink.
    for target in targets:
        if target.parent.resolve() != target.parent:
            raise ValueError(f"Refusing to clean through a directory symlink: {target}")

    for target in targets:
        remove(target)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
