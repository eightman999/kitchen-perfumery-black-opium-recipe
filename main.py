import os
import pathlib

TEXT = (
    "Black Opium-inspired perfume, 10ml: perfumer's alcohol 7g, black coffee accord oil 0.8g, "
    "vanilla oil 0.7g, jasmine oil 0.5g, orange blossom oil 0.4g, pear accord 0.2g, pink pepper "
    "oil 0.1g, patchouli 0.2g, cedarwood 0.1g. Mix oils, add alcohol, shake, macerate 2 weeks in "
    "the dark, rest 3 days. Patch test on inner elbow 24h first; keep off broken skin."
)


def main():
    output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
