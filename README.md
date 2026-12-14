# Lock the Character, Lock the Look

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-C41C83)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![GitHub repo](https://img.shields.io/badge/GitHub-bexjeh%2Flock--the--character--20261214-181717)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![make.fun entry](https://img.shields.io/badge/make.fun-Lock_the_Character-0E7C86)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A make.fun entry that writes one reusable AI video formula for keeping an
original animated character recognizable across scenes, with one consistent
voice, clean sound and a polished finish. The formula covers a reference
sheet and identity anchors, LoRA/seed continuity, a shot prompt template with
a negative prompt, voice and loudness defaults, lip-sync tolerance, upscale
and export settings, and troubleshooting fixes.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes `entry.txt` (UTF-8, under 1,000 characters) into the output
directory. With no `MAKEFUN_OUTPUT_DIR` set, it defaults to `/output`.
Python 3 standard library only; no dependencies.

## License

MIT. See [LICENSE](LICENSE) (`SPDX-License-Identifier: MIT`).
