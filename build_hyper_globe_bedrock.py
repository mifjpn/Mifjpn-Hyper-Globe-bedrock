import uuid
import time
import shutil
import zipfile
from pathlib import Path

from hyper_solver import write_json_nobom
from hyper_assets import (
    build_hyper_globe_expansion_animations,
    build_procedural_combat_foley_sounds,
    build_hanging_sign_128x_item_pbr,
    build_pack_icon,
)

BASE_DIR = Path.cwd()
PACK_DIR = BASE_DIR / "Mifjpn-Hyper-Globe-Bedrock"
MCPACK_PATH = BASE_DIR / "Mifjpn-Hyper-Globe-Bedrock.mcpack"


def package_mcpack(src_dir: Path, mcpack_path: Path):
    if mcpack_path.exists():
        mcpack_path.unlink()
    with zipfile.ZipFile(mcpack_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fp in sorted(src_dir.rglob("*")):
            if fp.is_file():
                zf.write(fp, fp.relative_to(src_dir).as_posix())


def main():
    t0 = time.perf_counter()
    if PACK_DIR.exists():
        shutil.rmtree(PACK_DIR)
    PACK_DIR.mkdir(parents=True, exist_ok=True)

    print("[1/4] Generating Grouby-compatible Combat/Utility Expansion Animations (Shield, Bow, Spear, Swap, Map, Sneak)...")
    build_hyper_globe_expansion_animations(PACK_DIR)

    print("[2/4] Synthesizing clean-room procedural aerodynamic swing & guard foley WAV audio...")
    build_procedural_combat_foley_sounds(PACK_DIR)

    print("[3/4] Synthesizing 128x PBR Hanging Sign Item Icons (all 12 wood species) & Hyper-Globe pack_icon.png...")
    build_hanging_sign_128x_item_pbr(PACK_DIR, res=128)
    build_pack_icon(PACK_DIR)

    print("[4/4] Writing manifest.json (min_engine_version: [1, 26, 0]) & packaging Mifjpn-Hyper-Globe-Bedrock.mcpack...")
    write_json_nobom(PACK_DIR / "manifest.json", {
        "format_version": 2,
        "header": {
            "name": "Mifjpn Hyper-Globe Combat & Utility Expansion (Bedrock)",
            "description": "Grouby Companion Expansion: Shield/Bow/Trident/Map/Sneak Kinetics, Procedural Swing Audio & 128x Hanging Sign PBR for Bedrock 26.0+",
            "uuid": str(uuid.uuid5(uuid.NAMESPACE_DNS, "mifjpn.hyper.globe.bedrock.expansion.header.v1")),
            "version": [1, 0, 0],
            "min_engine_version": [1, 26, 0]
        },
        "modules": [{
            "type": "resources",
            "uuid": str(uuid.uuid5(uuid.NAMESPACE_DNS, "mifjpn.hyper.globe.bedrock.expansion.module.v1")),
            "version": [1, 0, 0]
        }],
        "capabilities": ["pbr"]
    })

    package_mcpack(PACK_DIR, MCPACK_PATH)
    elapsed = time.perf_counter() - t0
    print(f"[OK] Built {PACK_DIR.name} in {elapsed:.2f}s -> {MCPACK_PATH.name} ({MCPACK_PATH.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()