#!/usr/bin/env python3
"""Build a QGIS plugin release zip from this repository."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


PLUGIN_DIR_NAME = "IdentifProj"

ROOT_FILES = [
    "__init__.py",
    "BBox2Coord.py",
    "IdentifProj.py",
    "IdentifProj_dockwidget.py",
    "IdentifProj_dockwidget_base.ui",
    "LICENSE",
    "README.md",
    "README.txt",
    "Point2Coord.py",
    "metadata.txt",
    "remove_resource_from_ui_file.py",
    "resources.py",
    "resources.qrc",
    "icon.png",
    "icon_full.png",
    "ensg.png",
    "open-licence.pdf",
    "refactor_data_crs.py",
]

ROOT_DIRS = [
    "config",
    "data",
    "help",
    "i18n",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build a clean QGIS plugin zip for release."
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Plugin repository root. Defaults to the parent of this script.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory where the zip will be written. Defaults to <source>/dist.",
    )
    parser.add_argument(
        "--keep-staging",
        action="store_true",
        help="Keep the temporary staging directory after writing the zip.",
    )
    return parser.parse_args()


def ensure_exists(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"Required path not found: {path}")


def copy_path(src: Path, dst: Path) -> None:
    if src.is_dir():
        shutil.copytree(
            src,
            dst,
            ignore=shutil.ignore_patterns(
                "__pycache__",
                "*.pyc",
                "*.pyo",
                ".DS_Store",
            ),
        )
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def build_staging_tree(source_root: Path, staging_root: Path) -> Path:
    plugin_root = staging_root / PLUGIN_DIR_NAME
    plugin_root.mkdir(parents=True, exist_ok=True)

    for relative_name in ROOT_FILES:
        src = source_root / relative_name
        ensure_exists(src)
        copy_path(src, plugin_root / relative_name)

    for relative_name in ROOT_DIRS:
        src = source_root / relative_name
        ensure_exists(src)
        copy_path(src, plugin_root / relative_name)

    return plugin_root


def create_zip_from_dir(source_dir: Path, zip_path: Path) -> None:
    with ZipFile(zip_path, "w", compression=ZIP_DEFLATED) as zip_file:
        for path in sorted(source_dir.rglob("*")):
            if path.is_dir():
                continue
            archive_name = path.relative_to(source_dir.parent)
            zip_file.write(path, archive_name)


def main() -> int:
    args = parse_args()

    source_root = args.source.resolve()
    output_dir = (args.output_dir or (source_root / "dist")).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    staging_root = output_dir / f"{PLUGIN_DIR_NAME}_staging"
    zip_path = output_dir / f"{PLUGIN_DIR_NAME}.zip"

    if staging_root.exists():
        shutil.rmtree(staging_root)
    if zip_path.exists():
        zip_path.unlink()

    try:
        build_staging_tree(source_root, staging_root)
        create_zip_from_dir(staging_root / PLUGIN_DIR_NAME, zip_path)
    except Exception as exc:  # pragma: no cover - CLI failure path
        print(f"Failed to build release zip: {exc}", file=sys.stderr)
        if staging_root.exists() and not args.keep_staging:
            shutil.rmtree(staging_root)
        return 1

    if not args.keep_staging:
        shutil.rmtree(staging_root)

    print(f"Created release zip: {zip_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
