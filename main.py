"""2 A.M. bank text entry."""
import os

ENTRY = (
    "it's me, your balance. you just bought a kayak at 2 a.m. "
    "we live in a studio. i'm now mostly kayak."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
