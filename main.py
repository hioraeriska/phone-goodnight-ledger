import os

LEDGER = "You burned 41% on TikTok at 2:47 a.m., 18% filming Biscuit, "
GRIEVANCE = "9% rereading Maya's 'k.' "
ACTION = "I already texted her 'he's asleep.' "
CLOSING = "Goodnight."


def build_line():
    return LEDGER + GRIEVANCE + ACTION + CLOSING


def validate(line):
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1 to 140 characters")
    if "\n" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    line = validate(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
