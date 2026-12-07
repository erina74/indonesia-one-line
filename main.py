"""Write the Indonesia line to /output/entry.txt.

The file must hold exactly the line: 165 characters, one line, no trailing
newline, inside the 280-character gate, so the entry passes the gate as
written. The line names three concrete things — sunrise over Bromo, rendang
in Padang, and strangers who insist you eat more — so it reads like someone
who has actually been there.
"""

import os

LINE = "Seventeen thousand islands, sunrise over Bromo, rendang in Padang, and strangers who insist you eat more — Indonesia doesn't ask you to visit, it dares you to leave."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
