"""Write a seven-day desk-break plan to /output/entry.txt."""

import os

# Seven short routines, kept under the 1,000-character limit.
PLAN = """7-Day Desk-Break Plan — no equipment, ≤5 min/day; stop if it hurts. Move slowly; never force a stretch.
Day 1 10am Neck/eyes: sit tall, feet flat; turn head L/R x5, ear to shoulder 10s/side; gaze far 20s, blink x10; breathe in 4, out 6 x4.
Day 2 after lunch Shoulders: roll back x10; squeeze blades 5s x6; arm across chest 15s/side; gaze far 20s; in 4, out 6 x4.
Day 3 3pm Back/hips: stand, hands on hips, lean back gently x5; march 60s; sit-to-stand x8; gaze far 20s; in 4, out 6 x4.
Day 4 10am Wrists/posture: palms pressed at chest 10s x3; spread fingers 5s x5; shake hands 20s; sit tall, chin tucked 30s; gaze far 20s; in 4, out 6 x4.
Day 5 after lunch Legs: hold desk, heel raises x12; calf stretch 20s/side; walk 60s; gaze far 20s; in 4, out 6 x4.
Day 6 3pm Reset: reach overhead 10s x3; side-bend 10s/side; shoulder rolls x8; warm palms over closed eyes 30s; in 4, out 6 x5.
Day 7 when stiff: repeat your 2 favourite moves 1 min each; gaze far 20s; in 4, out 6 x5. Back to work looser."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
