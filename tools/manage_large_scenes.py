#!/usr/bin/env python3
"""Manage netdisk-hosted large benchmark scenes (Bistro, SanMiguel, ZeroDay, IntelSponza).

Subcommands:
  unpack  - Safely extract <SceneName>.zip into Content/Scenes/
  pack    - Detect changes in Content/Scenes/<SceneName>/ and atomically re-pack zip
  status  - Read-only status summary of large scene directories and zip archives
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import time
import zipfile
from dataclasses import dataclass
from pathlib import Path

LARGE_SCENES: tuple[str, ...] = ("Bistro", "SanMiguel", "ZeroDay", "IntelSponza")

STORED_EXTENSIONS: frozenset[str] = frozenset({
    ".png", ".jpg", ".jpeg", ".webp", ".gif",
    ".mp3", ".ogg", ".flac", ".mp4", ".webm", ".zip", ".gz", ".7z",
})

IGNORED_FILE_NAMES: frozenset[str] = frozenset({
    ".ds_store", "thumbs.db", "desktop.ini",
})

IGNORED_SUFFIXES: tuple[str, ...] = (".uasset", ".tmp", ".swp")


def get_default_scenes_dir() -> Path:
    return Path(__file__).resolve().parent.parent


def format_size(num_bytes: int) -> str:
    if num_bytes >= 1024 ** 3:
        return f"{num_bytes / (1024 ** 3):.2f} GB"
    if num_bytes >= 1024 ** 2:
        return f"{num_bytes / (1024 ** 2):.2f} MB"
    if num_bytes >= 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes} B"


def is_cache_or_junk(rel_parts: tuple[str, ...], include_cache: bool) -> bool:
    if not rel_parts:
        return True
    name_lower = rel_parts[-1].lower()
    if name_lower in IGNORED_FILE_NAMES:
        return True
    if name_lower.endswith(".tmp") or name_lower.endswith(".swp"):
        return True
    if not include_cache:
        if any(p.lower() == "cache" for p in rel_parts[:-1]):
            return True
        if rel_parts[-1].lower().endswith(".uasset"):
            return True
    return False


def find_zip_for_scene(zip_dir: Path, scene_name: str) -> Path | None:
    exact = zip_dir / f"{scene_name}.zip"
    if exact.exists():
        return exact
    if not zip_dir.is_dir():
        return None
    target_lower = f"{scene_name.lower()}.zip"
    for entry in zip_dir.iterdir():
        if entry.is_file() and entry.name.lower() == target_lower:
            return entry
    return None


def is_safe_archive_path(target_root: Path, rel_path: str) -> Path | None:
    norm = rel_path.replace("\\", "/")
    if norm.startswith("/") or (len(norm) >= 2 and norm[1] == ":"):
        return None
    parts = [p for p in norm.split("/") if p not in ("", ".")]
    if any(p == ".." for p in parts):
        return None
    if not parts:
        return None
    root_resolved = target_root.resolve()
    dest = (root_resolved / Path(*parts)).resolve()
    try:
        dest.relative_to(root_resolved)
    except ValueError:
        return None
    return dest


def inspect_scene_files(scene_dir: Path, scene_name: str, include_cache: bool) -> dict[str, tuple[int, float]]:
    """Return mapping: arc_rel_path (forward slashes, prefixed with scene_name/) -> (size, mtime)."""
    files: dict[str, tuple[int, float]] = {}
    if not scene_dir.is_dir():
        return files
    for dirpath, dirnames, filenames in os.walk(scene_dir):
        rel_dir = Path(dirpath).relative_to(scene_dir)
        if not include_cache:
            dirnames[:] = [d for d in dirnames if d.lower() != "cache"]
        for fn in filenames:
            rel_path = rel_dir / fn
            parts = rel_path.parts
            if is_cache_or_junk(parts, include_cache=include_cache):
                continue
            full = Path(dirpath) / fn
            try:
                st = full.stat()
            except OSError:
                continue
            arc_name = "/".join((scene_name, *parts))
            files[arc_name] = (st.st_size, st.st_mtime)
    return files


@dataclass
class ZipInspection:
    valid: bool
    reason: str
    file_sizes: dict[str, int]
    zip_mtime: float = 0.0
    zip_size: int = 0
    has_scene_prefix: bool = False
    has_cache: bool = False


def inspect_zip(zip_path: Path, scene_name: str, include_cache: bool) -> ZipInspection:
    if not zip_path.exists():
        return ZipInspection(False, "压缩包不存在", {})
    try:
        st = zip_path.stat()
    except OSError as exc:
        return ZipInspection(False, f"无法读取状态: {exc}", {})
    if st.st_size == 0:
        return ZipInspection(False, "0 字节空文件", {}, st.st_mtime, 0)

    file_sizes: dict[str, int] = {}
    non_empty_entries: list[str] = []
    has_cache = False
    prefix_lower = f"{scene_name.lower()}/"

    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            for info in zf.infolist():
                norm = info.filename.replace("\\", "/")
                if not norm or norm.startswith("/"):
                    continue
                if info.is_dir() or norm.endswith("/"):
                    continue
                non_empty_entries.append(norm)
                parts = tuple(p for p in norm.split("/") if p and p != ".")
                if any(p.lower() == "cache" for p in parts[:-1]) or (parts and parts[-1].lower().endswith(".uasset")):
                    has_cache = True
                if not is_cache_or_junk(parts, include_cache=include_cache):
                    file_sizes[norm] = info.file_size
    except (zipfile.BadZipFile, OSError, ValueError) as exc:
        return ZipInspection(False, f"压缩包损坏: {exc}", {}, st.st_mtime, st.st_size)

    has_prefix = bool(non_empty_entries) and all(e.lower().startswith(prefix_lower) for e in non_empty_entries)
    return ZipInspection(True, "ok", file_sizes, st.st_mtime, st.st_size, has_prefix, has_cache)


def needs_repack(
    scene_files: dict[str, tuple[int, float]],
    zip_info: ZipInspection,
) -> tuple[bool, str]:
    if not zip_info.valid:
        return True, zip_info.reason
    disk_sizes = {k: v[0] for k, v in scene_files.items()}
    if set(disk_sizes.keys()) != set(zip_info.file_sizes.keys()):
        added = len(set(disk_sizes.keys()) - set(zip_info.file_sizes.keys()))
        removed = len(set(zip_info.file_sizes.keys()) - set(disk_sizes.keys()))
        return True, f"文件集合变化 (+{added} / -{removed})"
    for k, sz in disk_sizes.items():
        if zip_info.file_sizes.get(k) != sz:
            return True, f"文件大小变化: {k}"
    # Allow small filesystem timestamp tolerance (2 seconds for FAT/ZIP granularity)
    for k, (_, mtime) in scene_files.items():
        if mtime > zip_info.zip_mtime + 2.0:
            return True, f"文件修改时间更新: {k}"
    return False, "无改动"


def resolve_selected_scenes(requested: list[str] | None) -> list[str]:
    if not requested:
        return list(LARGE_SCENES)
    result: list[str] = []
    for name in requested:
        clean = name.strip().strip("/\\")
        if clean and clean not in result:
            result.append(clean)
    return result


def cmd_unpack(args: argparse.Namespace) -> int:
    scenes_dir = Path(args.scenes_dir).resolve()
    zip_dir = Path(args.zip_dir).resolve() if args.zip_dir else scenes_dir
    scenes = resolve_selected_scenes(args.scene)
    scenes_dir.mkdir(parents=True, exist_ok=True)

    had_error = False
    for scene_name in scenes:
        zip_path = find_zip_for_scene(zip_dir, scene_name)
        scene_dir = scenes_dir / scene_name
        print(f"\n[UNPACK] {scene_name}")

        if zip_path is None:
            print(f"  [SKIP] 未找到 {zip_dir / (scene_name + '.zip')}")
            had_error = True
            continue

        zinfo = inspect_zip(zip_path, scene_name, include_cache=args.include_cache)
        if not zinfo.valid:
            print(f"  [ERROR] {zip_path.name} 无效: {zinfo.reason}")
            had_error = True
            continue

        existing_uscenes = list(scene_dir.glob("*.uscene")) if scene_dir.is_dir() else []
        if existing_uscenes and not args.force:
            print(f"  [SKIP] 目标目录已存在场景文件 ({', '.join(p.name for p in existing_uscenes)})，如需覆盖请加 --force")
            continue

        extract_root = scenes_dir if zinfo.has_scene_prefix else scene_dir
        print(f"  源文件: {zip_path} ({format_size(zinfo.zip_size)})")
        print(f"  解压模式: {'保留顶层目录 -> ' if zinfo.has_scene_prefix else '补齐场景目录 -> '}{extract_root}")

        t0 = time.monotonic()
        extracted_count = 0
        skipped_cache = 0
        try:
            with zipfile.ZipFile(zip_path, "r") as zf:
                members = zf.infolist()
                # Validate all paths before extracting anything (Zip Slip protection)
                validated: list[tuple[zipfile.ZipInfo, Path]] = []
                for info in members:
                    norm = info.filename.replace("\\", "/")
                    if not norm or norm.endswith("/"):
                        continue
                    dest = is_safe_archive_path(extract_root, norm)
                    if dest is None:
                        raise ValueError(f"检测到不安全的压缩包路径 (Zip Slip): {info.filename}")
                    rel_parts = dest.relative_to(extract_root.resolve()).parts
                    if zinfo.has_scene_prefix and len(rel_parts) >= 2:
                        check_parts = rel_parts[1:]
                    else:
                        check_parts = rel_parts
                    if is_cache_or_junk(check_parts, include_cache=args.include_cache):
                        skipped_cache += 1
                        continue
                    validated.append((info, dest))

                total = len(validated)
                if args.force and scene_dir.exists():
                    # Remove existing non-cache contents only when all zip paths passed validation
                    shutil.rmtree(scene_dir)

                step = max(1, total // 10)
                for idx, (info, dest) in enumerate(validated, 1):
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    with zf.open(info, "r") as src, open(dest, "wb") as dst:
                        shutil.copyfileobj(src, dst, length=4 * 1024 * 1024)
                    extracted_count += 1
                    if idx == total or idx % step == 0:
                        pct = (idx / total * 100.0) if total else 100.0
                        print(f"  进度: {idx}/{total} ({pct:.0f}%)")
        except Exception as exc:
            print(f"  [ERROR] 解压失败: {exc}")
            had_error = True
            continue

        elapsed = time.monotonic() - t0
        uscenes = list(scene_dir.glob("*.uscene")) if scene_dir.is_dir() else []
        if not uscenes:
            print(f"  [WARN] 解压完成，但在 {scene_dir} 下未发现 .uscene 文件")
            had_error = True
        else:
            cache_note = f"，跳过缓存/杂项 {skipped_cache} 个" if skipped_cache else ""
            print(f"  [OK] 解压 {extracted_count} 个文件{cache_note}，耗时 {elapsed:.1f}s；场景: {', '.join(p.name for p in uscenes)}")

    return 1 if had_error else 0


def cmd_pack(args: argparse.Namespace) -> int:
    scenes_dir = Path(args.scenes_dir).resolve()
    out_dir = Path(args.out_dir).resolve() if args.out_dir else scenes_dir
    scenes = resolve_selected_scenes(args.scene)
    out_dir.mkdir(parents=True, exist_ok=True)

    had_error = False
    for scene_name in scenes:
        scene_dir = scenes_dir / scene_name
        zip_path = out_dir / f"{scene_name}.zip"
        tmp_path = out_dir / f"{scene_name}.zip.tmp"
        print(f"\n[PACK] {scene_name}")

        if not scene_dir.is_dir():
            print(f"  [SKIP] 场景目录不存在: {scene_dir}")
            had_error = True
            continue

        scene_files = inspect_scene_files(scene_dir, scene_name, include_cache=args.include_cache)
        if not scene_files:
            print(f"  [SKIP] 场景目录无有效可打包文件: {scene_dir}")
            had_error = True
            continue

        zinfo = inspect_zip(zip_path, scene_name, include_cache=args.include_cache)
        should_pack, reason = (True, "强制重新打包 (--force)") if args.force else needs_repack(scene_files, zinfo)
        if not should_pack:
            print(f"  [SKIP] {zip_path.name} {reason} ({format_size(zinfo.zip_size)})")
            continue

        print(f"  触发原因: {reason}")
        print(f"  待打包文件: {len(scene_files)} 个，总原始大小: {format_size(sum(v[0] for v in scene_files.values()))}")

        t0 = time.monotonic()
        sorted_items = sorted(scene_files.keys())
        total = len(sorted_items)
        step = max(1, total // 10)
        try:
            if tmp_path.exists():
                tmp_path.unlink()
            with zipfile.ZipFile(
                tmp_path,
                mode="w",
                allowZip64=True,
                compresslevel=max(0, min(9, int(args.level))),
            ) as zf:
                for idx, arc_name in enumerate(sorted_items, 1):
                    # arc_name is "<scene_name>/<rel_parts...>"
                    rel_under_scene = arc_name.split("/", 1)[1]
                    src_file = scene_dir / rel_under_scene
                    ext = src_file.suffix.lower()
                    comp = zipfile.ZIP_STORED if ext in STORED_EXTENSIONS else zipfile.ZIP_DEFLATED
                    zf.write(src_file, arcname=arc_name, compress_type=comp)
                    if idx == total or idx % step == 0:
                        pct = (idx / total * 100.0) if total else 100.0
                        print(f"  进度: {idx}/{total} ({pct:.0f}%)")

            # Verify archive readability before atomic replace
            verify = inspect_zip(tmp_path, scene_name, include_cache=args.include_cache)
            if not verify.valid:
                raise RuntimeError(f"生成的临时压缩包校验失败: {verify.reason}")

            os.replace(tmp_path, zip_path)
        except Exception as exc:
            if tmp_path.exists():
                try:
                    tmp_path.unlink()
                except OSError:
                    pass
            print(f"  [ERROR] 打包失败: {exc}")
            had_error = True
            continue

        elapsed = time.monotonic() - t0
        final_size = zip_path.stat().st_size
        print(f"  [OK] 已生成 {zip_path} ({format_size(final_size)})，耗时 {elapsed:.1f}s")
        print(f"  [TODO] 请将更新后的 {zip_path.name} 上传覆盖网盘对应文件。")

    return 1 if had_error else 0


def cmd_status(args: argparse.Namespace) -> int:
    scenes_dir = Path(args.scenes_dir).resolve()
    zip_dir = Path(args.zip_dir).resolve() if args.zip_dir else scenes_dir
    scenes = resolve_selected_scenes(args.scene)

    print(f"场景目录: {scenes_dir}")
    print(f"压缩包目录: {zip_dir}\n")
    print(f"{'Scene':<12} {'Dir':<6} {'Files':>6} {'ZipSize':>10} {'ZipState':<20} {'Action'}")
    print("-" * 80)

    for scene_name in scenes:
        scene_dir = scenes_dir / scene_name
        zip_path = find_zip_for_scene(zip_dir, scene_name)
        dir_ok = scene_dir.is_dir()
        scene_files = inspect_scene_files(scene_dir, scene_name, include_cache=args.include_cache) if dir_ok else {}

        if zip_path is None:
            zip_size_str = "-"
            zip_state = "MISSING"
            action = "需要打包 (pack)" if scene_files else "缺失场景与压缩包"
        else:
            zinfo = inspect_zip(zip_path, scene_name, include_cache=args.include_cache)
            zip_size_str = format_size(zinfo.zip_size)
            if not zinfo.valid:
                zip_state = zinfo.reason[:20]
                action = "需要重打包 (pack)" if scene_files else "压缩包损坏，需重下"
            else:
                zip_state = "OK (含Cache)" if zinfo.has_cache else "OK"
                if not scene_files:
                    action = "需要解压 (unpack)"
                else:
                    dirty, why = needs_repack(scene_files, zinfo)
                    action = f"需重打包: {why}" if dirty else "已同步"

        print(f"{scene_name:<12} {('YES' if dir_ok else 'NO'):<6} {len(scene_files):>6} {zip_size_str:>10} {zip_state:<20} {action}")

    return 0


def build_parser() -> argparse.ArgumentParser:
    default_dir = str(get_default_scenes_dir())
    parser = argparse.ArgumentParser(description="管理 UnicornEngine 网盘托管超大型场景 ZIP 包")
    sub = parser.add_subparsers(dest="command", required=True)

    p_unpack = sub.add_parser("unpack", help="从 <SceneName>.zip 自动解压到场景目录")
    p_unpack.add_argument("--scene", action="append", help="指定场景名（可多次指定，默认全部四大场景）")
    p_unpack.add_argument("--scenes-dir", default=default_dir, help="目标场景根目录")
    p_unpack.add_argument("--zip-dir", default=None, help="压缩包所在目录（默认同 --scenes-dir）")
    p_unpack.add_argument("--force", action="store_true", help="覆盖已存在的场景目录")
    p_unpack.add_argument("--include-cache", action="store_true", help="同时解压 Cache/ 与 *.uasset")
    p_unpack.set_defaults(func=cmd_unpack)

    p_pack = sub.add_parser("pack", help="检测场景改动并自动重新打包为 <SceneName>.zip")
    p_pack.add_argument("--scene", action="append", help="指定场景名（可多次指定，默认全部四大场景）")
    p_pack.add_argument("--scenes-dir", default=default_dir, help="源场景根目录")
    p_pack.add_argument("--out-dir", default=None, help="输出压缩包目录（默认同 --scenes-dir）")
    p_pack.add_argument("--force", action="store_true", help="忽略改动检测，强制重新打包")
    p_pack.add_argument("--include-cache", action="store_true", help="同时打包 Cache/ 与 *.uasset")
    p_pack.add_argument("--level", type=int, default=6, help="Deflate 压缩等级 0~9（默认 6）")
    p_pack.set_defaults(func=cmd_pack)

    p_status = sub.add_parser("status", help="只读查看大场景目录与 ZIP 压缩包状态")
    p_status.add_argument("--scene", action="append", help="指定场景名（可多次指定，默认全部四大场景）")
    p_status.add_argument("--scenes-dir", default=default_dir, help="场景根目录")
    p_status.add_argument("--zip-dir", default=None, help="压缩包所在目录（默认同 --scenes-dir）")
    p_status.add_argument("--include-cache", action="store_true", help="统计时包含 Cache/ 与 *.uasset")
    p_status.set_defaults(func=cmd_status)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
