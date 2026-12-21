from pathlib import Path
import numpy as np
from PIL import Image

from hyper_solver import fbm_2d, height_to_normal_dx, save_mono_wav, save_pbr_triplet, write_json_nobom

HANGING_SIGNS = [
    ("oak_hanging_sign",       (0.67, 0.54, 0.34), (0.42, 0.31, 0.19), 101),
    ("spruce_hanging_sign",    (0.46, 0.34, 0.21), (0.24, 0.16, 0.10), 127),
    ("birch_hanging_sign",     (0.78, 0.71, 0.51), (0.64, 0.58, 0.42), 151),
    ("jungle_hanging_sign",    (0.64, 0.46, 0.32), (0.38, 0.28, 0.16), 179),
    ("acacia_hanging_sign",    (0.69, 0.38, 0.22), (0.42, 0.39, 0.35), 211),
    ("dark_oak_hanging_sign",  (0.29, 0.19, 0.10), (0.19, 0.13, 0.08), 239),
    ("mangrove_hanging_sign",  (0.49, 0.23, 0.20), (0.33, 0.22, 0.18), 269),
    ("cherry_hanging_sign",    (0.90, 0.71, 0.69), (0.32, 0.18, 0.22), 293),
    ("pale_oak_hanging_sign",  (0.86, 0.84, 0.81), (0.42, 0.40, 0.39), 317),
    ("bamboo_hanging_sign",    (0.77, 0.69, 0.33), (0.52, 0.60, 0.24), 347),
    ("crimson_hanging_sign",   (0.45, 0.21, 0.31), (0.32, 0.12, 0.20), 379),
    ("warped_hanging_sign",    (0.18, 0.45, 0.44), (0.20, 0.15, 0.26), 409),
]


def build_hyper_globe_expansion_animations(pack_root: Path):
    anim_dir = pack_root / "animations"

    fp_expansion = {
        "format_version": "1.8.0",
        "animations": {
            "animation.player.first_person.swap_item": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "position": [
                            "0.0",
                            "-11.5 * (1.0 - variable.player_arm_height)",
                            "-2.2 * (1.0 - variable.player_arm_height)"
                        ],
                        "rotation": [
                            "24.0 * (1.0 - variable.player_arm_height)",
                            "0.0",
                            "-12.0 * (1.0 - variable.player_arm_height)"
                        ]
                    }
                }
            },
            "animation.player.first_person.shield_block": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "position": [
                            "-3.6 + math.sin(q.life_time * 120.0) * 0.14",
                            "1.4 + math.cos(q.life_time * 150.0) * 0.16",
                            "-2.4"
                        ],
                        "rotation": ["-18.0", "52.0", "-8.0"]
                    },
                    "leftarm": {
                        "position": [
                            "3.6 - math.sin(q.life_time * 120.0) * 0.14",
                            "1.4 + math.cos(q.life_time * 150.0) * 0.16",
                            "-2.4"
                        ],
                        "rotation": ["-18.0", "-52.0", "8.0"]
                    }
                }
            },
            "animation.player.first_person.map_hold": {
                "loop": True,
                "bones": {
                    "leftarm": {
                        "position": [
                            "-16.25 + math.sin(q.life_time * 110.0) * 0.16",
                            "-10.75 - variable.map_angle * 8.0 + (q.is_sneaking ? -1.2 : 0.0) - math.abs(math.cos(q.walk_distance * 180.0)) * q.modified_move_speed * 0.75",
                            "9.0 - variable.map_angle * 8.0"
                        ],
                        "rotation": ["40.0", "-20.0", "-155.0"]
                    },
                    "rightarm": {
                        "position": [
                            "16.25 - math.sin(q.life_time * 110.0) * 0.16",
                            "-10.75 - variable.map_angle * 8.0 + (q.is_sneaking ? -1.2 : 0.0) - math.abs(math.cos(q.walk_distance * 180.0)) * q.modified_move_speed * 0.75",
                            "9.0 - variable.map_angle * 8.0"
                        ],
                        "rotation": ["40.0", "20.0", "155.0"]
                    }
                }
            },
            "animation.player.first_person.crossbow_hold": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "position": ["-3.2", "-1.2 + math.sin(q.life_time * 130.0) * 0.12", "-2.5"],
                        "rotation": ["-6.0", "-18.0", "6.0"]
                    },
                    "leftarm": {
                        "position": ["2.6", "-3.0 + math.sin(q.life_time * 130.0) * 0.12", "-4.5"],
                        "rotation": ["18.0", "38.0", "-22.0"]
                    }
                }
            }
        }
    }
    write_json_nobom(anim_dir / "mifjpn_hyper_globe_firstperson.animation.json", fp_expansion)

    tp_expansion = {
        "format_version": "1.8.0",
        "animations": {
            "animation.humanoid.bow_and_arrow": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "rotation": [
                            "q.target_x_rotation - 91.5 + math.sin(q.life_time * 620.0) * 0.55 - this",
                            "q.target_y_rotation - 5.5 - this",
                            "math.cos(q.life_time * 540.0) * 0.45"
                        ]
                    },
                    "leftarm": {
                        "rotation": [
                            "q.target_x_rotation - 90.0 - this",
                            "q.target_y_rotation + 27.5 - this",
                            "0.0"
                        ]
                    }
                }
            },
            "animation.humanoid.brandish_spear": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "rotation": [
                            "this * -0.5 - 162.0 - 22.5 * variable.charge_amount + math.sin(q.life_time * 320.0) * 1.4",
                            "-this - 8.0 * variable.charge_amount",
                            "math.cos(q.life_time * 260.0) * 1.2"
                        ]
                    },
                    "leftarm": {
                        "rotation": [
                            "this * 0.6 - 24.0 * variable.charge_amount",
                            "12.0 * variable.charge_amount",
                            "-14.0 * variable.charge_amount"
                        ]
                    }
                }
            },
            "animation.player.shield_block_main_hand": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "rotation": ["-26.0 + math.sin(q.life_time * 140.0) * 1.2", "-32.0", "-10.0"]
                    },
                    "rightitem": {
                        "position": [-1.0, -3.0, 0.0],
                        "rotation": [0.0, -60.0, -45.0]
                    }
                }
            },
            "animation.player.shield_block_off_hand": {
                "loop": True,
                "bones": {
                    "leftarm": {
                        "rotation": ["-26.0 + math.sin(q.life_time * 140.0) * 1.2", "32.0", "10.0"]
                    },
                    "leftitem": {
                        "position": [1.0, -3.0, 0.0],
                        "rotation": [0.0, 60.0, 45.0]
                    }
                }
            },
            "animation.humanoid.sneaking": {
                "loop": True,
                "bones": {
                    "body": {"rotation": ["0.5 - this", "0.0", "0.0"], "position": [0.0, -1.35, 0.0]},
                    "head": {"position": [0.0, -1.15, -0.35]},
                    "rightarm": {"rotation": ["-5.7 + math.sin(q.life_time * 110.0) * 1.2", "0.0", "4.0"]},
                    "leftarm": {"rotation": ["-5.7 - math.sin(q.life_time * 110.0) * 1.2", "0.0", "-4.0"]},
                    "rightleg": {"position": [0.0, -0.1, 3.8]},
                    "leftleg": {"position": [0.0, -0.1, 3.8]}
                }
            }
        }
    }
    write_json_nobom(anim_dir / "mifjpn_hyper_globe_humanoid.animation.json", tp_expansion)


def build_procedural_combat_foley_sounds(pack_root: Path):
    snd_dir = pack_root / "sounds" / "mifjpn_hyper"
    sr = 22050
    rng = np.random.default_rng(202612)

    for idx, (dur, f_hi, f_lo) in enumerate([(0.19, 680.0, 220.0), (0.21, 560.0, 185.0)], start=1):
        t = np.linspace(0.0, dur, int(sr * dur), endpoint=False, dtype=np.float32)
        env = np.power(np.sin(np.pi * np.power(t / dur, 0.72)), 2.2)
        phase = 2.0 * np.pi * (f_hi * t + 0.5 * (f_lo - f_hi) * (t * t) / dur)
        white = rng.standard_normal(t.shape[0]).astype(np.float32)
        air = np.convolve(white, np.array([0.12, 0.22, 0.32, 0.22, 0.12], dtype=np.float32), mode="same")
        sig = (air * 0.62 + np.sin(phase) * 0.24) * env * 0.58
        save_mono_wav(snd_dir / f"hyper_swing_{idx}.wav", sig, sample_rate=sr)

    t_b = np.linspace(0.0, 0.14, int(sr * 0.14), endpoint=False, dtype=np.float32)
    env_b = np.exp(-t_b * 34.0)
    thud = (np.sin(2.0 * np.pi * 145.0 * t_b) * 0.55 + np.sin(2.0 * np.pi * 420.0 * t_b) * np.exp(-t_b * 75.0) * 0.35) * env_b * 0.60
    save_mono_wav(snd_dir / "hyper_guard.wav", thud, sample_rate=sr)

    write_json_nobom(pack_root / "sounds" / "sound_definitions.json", {
        "format_version": "1.14.0",
        "sound_definitions": {
            "game.player.attack.nodamage": {
                "category": "player",
                "sounds": [
                    {"name": "sounds/mifjpn_hyper/hyper_swing_1", "volume": 0.72, "pitch": 1.0},
                    {"name": "sounds/mifjpn_hyper/hyper_swing_2", "volume": 0.72, "pitch": 1.04}
                ]
            },
            "armor.equip_leather": {
                "category": "player",
                "sounds": [
                    {"name": "sounds/mifjpn_hyper/hyper_guard", "volume": 0.75, "pitch": 1.0}
                ]
            }
        }
    })


def build_hanging_sign_128x_item_pbr(pack_root: Path, res: int = 128):
    items_dir = pack_root / "textures" / "items"
    ux = np.linspace(-1.0, 1.0, res, dtype=np.float32)
    vy = np.linspace(-1.0, 1.0, res, dtype=np.float32)
    yy, xx = np.meshgrid(vy, ux, indexing="ij")

    in_bar = (np.abs(xx) <= 0.76) & (yy >= -0.78) & (yy <= -0.60)
    in_chains = ((np.abs(np.abs(xx) - 0.46) <= 0.085) & (yy >= -0.60) & (yy <= -0.18)) & (~((np.abs(np.abs(xx) - 0.46) <= 0.032) & (np.sin(yy * 28.0) > 0.0)))
    in_board = (np.abs(xx) <= 0.68) & (yy >= -0.18) & (yy <= 0.74)
    in_bevel = (np.abs(xx) <= 0.58) & (yy >= -0.08) & (yy <= 0.64)
    in_clamps = (np.abs(np.abs(xx) - 0.46) <= 0.10) & (yy >= -0.20) & (yy <= -0.06)

    mask = in_bar | in_chains | in_board | in_clamps

    for item_id, plank_c, trim_c, seed in HANGING_SIGNS:
        n_wood = fbm_2d((xx + 1.0) * 6.0, (yy + 1.0) * 20.0, octaves=4, seed=seed)
        n_iron = fbm_2d((xx + 1.0) * 18.0, (yy + 1.0) * 18.0, octaves=3, seed=seed + 31)

        pc = np.array(plank_c, dtype=np.float32) * (0.84 + 0.28 * n_wood[..., None])
        tc = np.array(trim_c, dtype=np.float32) * (0.82 + 0.28 * n_wood[..., None])
        ic = np.array([0.28, 0.30, 0.34], dtype=np.float32) * (0.76 + 0.38 * n_iron[..., None])

        slats = np.abs(np.sin((yy - 0.28) * 14.0)) < 0.07
        board_col = np.where(in_bevel[..., None], pc * np.where(slats[..., None], 0.86, 1.0), tc * 0.92)

        rgb = np.zeros((res, res, 3), dtype=np.float32)
        rgb = np.where(in_bar[..., None], np.clip(tc, 0.0, 1.0), rgb)
        rgb = np.where(in_board[..., None], np.clip(board_col, 0.0, 1.0), rgb)
        rgb = np.where((in_chains | in_clamps)[..., None], np.clip(ic, 0.0, 1.0), rgb)

        h = np.where(in_bar, 0.64 + n_wood * 0.12, 0.0)
        h = np.where(in_board, np.where(in_bevel, 0.50 - slats.astype(np.float32) * 0.08 + n_wood * 0.10, 0.60), h)
        h = np.where(in_chains | in_clamps, 0.76 + n_iron * 0.10, h)

        m_out = np.where(in_chains | in_clamps, 228.0, 0.0)
        r_out = np.where(in_chains | in_clamps, 68.0, 168.0 - n_wood * 20.0)

        rgba = np.concatenate([np.clip(np.rint(rgb * 255.0), 0, 255).astype(np.uint8), np.where(mask, 255, 0).astype(np.uint8)[..., None]], axis=-1)
        norm = height_to_normal_dx(h, strength=3.6)
        mer = np.stack([
            np.clip(np.rint(m_out), 0, 255).astype(np.uint8),
            np.zeros((res, res), dtype=np.uint8),
            np.clip(np.rint(r_out), 0, 255).astype(np.uint8),
            np.full((res, res), 255, dtype=np.uint8)
        ], axis=-1)
        save_pbr_triplet(items_dir, item_id, rgba, norm, mer)


def build_pack_icon(pack_root: Path):
    res = 128
    yy, xx = np.meshgrid(np.linspace(-1.0, 1.0, res, dtype=np.float32), np.linspace(-1.0, 1.0, res, dtype=np.float32), indexing="ij")
    r = np.sqrt(xx * xx + yy * yy)
    n1 = fbm_2d(xx * 14.0 + 1.5, yy * 14.0 + 2.5, octaves=4, seed=523)

    bg = (
        np.array([0.05, 0.07, 0.12], np.float32) * (1.0 - np.clip(r * 0.54, 0.0, 0.74))[..., None]
        + np.array([0.14, 0.36, 0.68], np.float32) * np.exp(-(r ** 2) * 2.0)[..., None] * 0.68
    )
    border = ((np.abs(xx) > 0.92) | (np.abs(yy) > 0.92)) & ((np.abs(xx) < 0.97) & (np.abs(yy) < 0.97))
    bg = np.where(border[..., None], np.array([0.36, 0.84, 0.98], np.float32), bg)

    o1 = np.abs(((xx * 0.85 + yy * 0.52) / 0.78) ** 2 + ((-xx * 0.52 + yy * 0.85) / 0.28) ** 2 - 1.0) <= 0.11
    o2 = np.abs(((xx * 0.85 - yy * 0.52) / 0.78) ** 2 + ((xx * 0.52 + yy * 0.85) / 0.28) ** 2 - 1.0) <= 0.09

    gx = xx * 0.90 - yy * 0.42
    gy = xx * 0.42 + yy * 0.90
    d_fist = (gx / 0.35) ** 2 + ((gy + 0.08) / 0.31) ** 2
    in_fist = d_fist <= 1.0
    in_thumb = (((gx + 0.28) / 0.15) ** 2 + ((gy + 0.00) / 0.20) ** 2) <= 1.0
    in_vambrace = (np.abs(gx) <= 0.26) & (gy >= 0.16) & (gy <= 0.54)
    in_plate = (np.abs(gx) <= 0.30) & (np.abs(gy + 0.12) <= 0.11)
    in_core = ((gx / 0.10) ** 2 + ((gy + 0.12) / 0.10) ** 2) <= 1.0

    dome = np.sqrt(np.clip(1.0 - np.minimum(d_fist, 1.0), 0.0, 1.0))
    gauntlet_col = np.array([0.18, 0.34, 0.68], np.float32) * (0.52 + 0.58 * dome[..., None]) * (0.86 + 0.26 * n1[..., None])
    gold_col = np.array([0.96, 0.78, 0.26], np.float32) * (0.80 + 0.30 * n1[..., None])
    cyan_glow = np.array([0.42, 0.94, 1.00], np.float32)

    canvas = bg.copy()
    canvas = np.where((o1 | o2)[..., None], cyan_glow * 0.85, canvas)
    canvas = np.where(in_vambrace[..., None], np.clip(gold_col * 0.78, 0.0, 1.0), canvas)
    canvas = np.where((in_fist | in_thumb)[..., None], np.clip(gauntlet_col, 0.0, 1.0), canvas)
    canvas = np.where(in_plate[..., None], np.clip(gold_col, 0.0, 1.0), canvas)
    canvas = np.where(in_core[..., None], cyan_glow, canvas)

    u8 = np.concatenate([np.clip(np.rint(np.clip(canvas, 0.0, 1.0) * 255.0), 0, 255).astype(np.uint8), np.full((res, res, 1), 255, dtype=np.uint8)], axis=-1)
    Image.fromarray(u8).save(pack_root / "pack_icon.png", format="PNG", compress_level=5)