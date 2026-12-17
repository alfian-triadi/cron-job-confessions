import os

LINE = (
    "Sorry, '* * * * *' looked like a five-star review, so your monthly "
    "job did 1,440 encores a day. The inbox begs for an intermission."
)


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
