"""Preview LF normalization and non-CSV BOM removal. CSV keeps its original BOM state."""
from chk_encoding import main


if __name__ == "__main__":
    raise SystemExit(main(fix=True))
