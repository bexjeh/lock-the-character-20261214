"""Mira-lock formula emitter: one reusable character-consistency recipe."""
import os
from pathlib import Path

mira_look_lines = [
    "1 SHEET: front/side/back/3-4, 8 expressions, 6 poses, grey bg, fixed light. Mira fixed: round face, amber eyes, left-cheek mole, teal bob #0E7C86, mustard hoodie #E9B44C, navy shorts, sneakers, 4-head body.",
    "2 IDENTITY: LoRA 30 crops rank16 lr1e-4 1500 steps, trigger mira_lock; seed=7000+shot#, ref0.85, identity0.80, denoise0.45-0.60. Lock wardrobe, red satchel, palette, room layout; match-cut pose, 6f dissolve=time jump.",
    "3 TEMPLATE: 'mira_lock [action/emotion], [place], [35mm camera/move], [light], flat 3D, teal/mustard/navy' NEG: morphing face, extra fingers, hair/outfit change, text, watermark, blur.",
    "4 SOUND: cloned warm alto 180-220Hz, 145wpm, 0.35s pauses, TTS seed fixed temp0.3; dialogue -16LUFS, music -28, SFX -24 duck-6dB, cue on action; lip-sync <40ms, check b/p/m.",
    "5 FINISH: 24fps, deflicker0.6, inpaint face/hands, 2x upscale 1920x1080, pans to 48fps, grain0.04; H.264 CRF16 AAC320k -14LUFS TP-1dB. FIX drift ref0.95 denoise0.35; swap mask/repaint; flicker reseed/4s.",
]


def emit_mira_formula() -> None:
    mira_out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    mira_out_dir.mkdir(parents=True, exist_ok=True)
    (mira_out_dir / "entry.txt").write_text("\n".join(mira_look_lines), encoding="utf-8")


if __name__ == "__main__":
    emit_mira_formula()
# mira_lock sheet-to-export chain: identity, voice and finish stay pinned per shot
