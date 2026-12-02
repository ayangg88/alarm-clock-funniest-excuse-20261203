from pathlib import Path


ENTRY = "I rang once. Your cat looked at me. We both chose life."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
