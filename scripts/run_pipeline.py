from __future__ import annotations

import subprocess
from pathlib import Path


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    output = repo_root / "docs" / "dernier_rapport.md"
    subprocess.run(
        [
            "python",
            "-m",
            "veille.run",
            "--config",
            str(repo_root / "config" / "sources.json"),
            "--output",
            str(output),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
