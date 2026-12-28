import os

SENTENCE = (
    "I've been slapped on the head nine times every weekday morning since "
    "2020 by someone who calls it 'five more minutes,' so today I took all "
    "of those minutes at once and let your boss make the wake-up call."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
