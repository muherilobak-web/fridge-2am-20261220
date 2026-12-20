import os

LINE = "I've hummed through your 2 AM resignation rehearsals; the Greek yogurt expired in March and still quit before you."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
