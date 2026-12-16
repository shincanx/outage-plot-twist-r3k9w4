import os

ENTRY = "3:00 a.m. plot twist: production is down, we're wide awake and on it, your data is safe — next update in 15 minutes."


def main():
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
