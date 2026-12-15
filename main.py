from pathlib import Path

ENTRY = "Sorry I'm late — the bakery gave me a free sample, and leaving felt like shoplifting, so I now own nine muffins."

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
