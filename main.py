import os

# Revised: make the monthly-vs-every-minute math explicit
# (1,440 runs/day x 30 days = 43,200) and tighten the punchline.
LINE = (
    "Sorry — I read '* * * * *' as five stars, so your monthly job ran "
    "every minute: 43,200 encores in 30 days. The inbox wants a union."
)

assert "\n" not in LINE, "entry must be exactly one line"
assert len(LINE) <= 140, f"entry is {len(LINE)} chars, limit is 140"


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
