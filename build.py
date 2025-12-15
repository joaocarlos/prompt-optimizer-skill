#!/usr/bin/env python3
"""
Build script for prompt-optimizer skill
Usage: python3 build.py
"""

import os
import zipfile
from datetime import datetime
from pathlib import Path


def build_skill():
    """Package skill into .skill file"""

    # Paths
    skill_dir = Path("skill")
    output_dir = Path("dist")
    output_dir.mkdir(exist_ok=True)

    base_name = "prompt-optimizer"

    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d")
    output_file = output_dir / f"{base_name}-{timestamp}.skill"

    # Create zip (skill files are just renamed zips)
    with zipfile.ZipFile(output_file, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(skill_dir):
            for file in files:
                file_path = Path(root) / file
                arcname = file_path.relative_to(skill_dir.parent)
                zipf.write(file_path, arcname)
                print(f"  Added: {arcname}")

    print(f"\n✅ Skill packaged: {output_file}")
    print(f"   Size: {output_file.stat().st_size / 1024:.1f} KB")

    # Also create version without timestamp
    latest_file = output_dir / f"{base_name}.skill"
    if latest_file.exists():
        latest_file.unlink()
    import shutil

    shutil.copy2(output_file, latest_file)
    print(f"   Latest: {latest_file}")


if __name__ == "__main__":
    build_skill()
