import os
import pathlib

TEXT = (
    "Inspired-by Black Opium perfume (not the original), 10ml small batch: perfumer's alcohol 7.0g; "
    "black coffee accord 0.8g; vanilla 0.7g; jasmine 0.5g; orange blossom 0.4g; pear accord 0.2g; "
    "pink pepper 0.1g; patchouli 0.2g; cedarwood 0.1g. Steps: blend all oils in a glass vial, add "
    "alcohol, cap and shake 30 seconds. Macerate 14 days in a cool dark place, shaking daily, then "
    "cure 3 more days. Safety: patch test a drop on the inner elbow and wait 24 hours; do not use "
    "on broken skin; keep away from eyes and flames."
)


def main():
    output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
