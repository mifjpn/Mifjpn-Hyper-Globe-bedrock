# Mifjpn Hyper-Globe Combat & Utility Expansion — Bedrock Edition

![Bedrock](https://img.shields.io/badge/Bedrock_%26_Pocket-26.0%2B-0078D4?style=flat-square)
![Engine](https://img.shields.io/badge/min__engine__version-1.26.0-1f6feb?style=flat-square)
![Companion](https://img.shields.io/badge/Grouby_Companion-Shield_Bow_Spear_Map_Foley-2563eb?style=flat-square)
![Pipeline](https://img.shields.io/badge/RenderDragon-Vibrant_Visuals_PBR-8957e5?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-2ea043?style=flat-square)

Procedural **Grouby Companion Combat & Utility Expansion: Shield/Bow/Trident/Map/Sneak Kinetics, Synthesized Foley Audio & 128x128 Hanging Sign PBR (`Mifjpn-Hyper-Globe-Bedrock.mcpack`)** engineered from scratch for **Minecraft Bedrock & Pocket Edition 26.0+** (`min_engine_version: 1.26.0`, RenderDragon / Vibrant Visuals).

外部音源・画像・第三者アセットを使用せず、**`Mifjpn-Grouby-Bedrock`（素手パンチ＆歩行スイング）と干渉せず同時に機能する 1人称・3人称の盾防御・アイテム持ち替え・地図確認・弓引き・槍／トライデント投擲溜め・スニーク姿勢の Molang モーション**、数式波形合成による風切り・ガード効果音（`.wav`）、および全12樹種の吊り看板 128x128 アイテム PBR を `NumPy` + `Pillow` + 標準 `wave` から自動合成する拡張パック（MITライセンス）です。

---

## Key Features / 技術仕様

* **Non-Overlapping Companion Kinetics for Grouby (`animations/mifjpn_hyper_globe_*.animation.json`)**
  * First-person: `swap_item` wrist snap, `shield_block` angled brace, `map_hold` walk inertia, and `crossbow_hold` breathing poise.
  * Third-person & Pocket Paper-Doll: `bow_and_arrow` draw-tension micro-tremor, `brandish_spear` charge poise, `shield_block_main_hand` / `off_hand`, and balanced `sneaking` posture.
* **Pure-Math Procedural Combat Foley Audio (`sounds/mifjpn_hyper/*.wav`)**
  * Synthesizes chirped aerodynamic swing swooshes and damped leather/buckler brace thuds directly from `NumPy` waveforms.
* **128x128 Hanging Sign Item PBR Icons (All 12 Wood Species incl. Pale Oak & Cherry)**
  * Carved bevel boards, timber top bars, and wrought-iron suspension chains (`M=228, R=68`).

---

## License

MIT License