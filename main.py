import os

ENTRY = (
    "Sorry I'm late: the 8:10 bus driver stopped so Mrs. Alvarez "
    "could finish telling her late husband's photo about our exam "
    "— all 23 passengers waited, and she ended, 'He says good luck.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
