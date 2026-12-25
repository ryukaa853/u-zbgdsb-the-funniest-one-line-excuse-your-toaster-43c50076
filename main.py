import os

LINE = (
    "You check your teeth in my chrome side but let March's raisin bagel "
    "fossilize in my crumb tray, so I wrote my performance review in charcoal."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
