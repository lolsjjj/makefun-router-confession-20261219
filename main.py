# Author: lolsjjj — a router confession in one deadpan line.
import os

LINE = "11:47 nightly, your ex uses my password; I choose death."


def write_to(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")

    for directory in candidates:
        try:
            write_to(directory)
            return
        except OSError:
            continue

    # Last resort for local runs where /output is not writable.
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
