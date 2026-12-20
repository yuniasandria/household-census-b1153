import os
from pathlib import Path

SENTENCE = (
    "When Wi-Fi dies, I run a 10-minute household census, relearn "
    "everyone's name and hobby, and promote the houseplant to landlord "
    "because it is the only resident who never asked for the password."
)


def output_path() -> Path:
    raw = os.environ.get("ENTRY_OUT", "").strip()
    if not raw:
        return Path("/output/entry.txt")
    path = Path(raw)
    if raw.endswith("/") or path.is_dir() or not path.suffix:
        return path / "entry.txt"
    return path


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
