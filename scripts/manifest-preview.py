"""Script that consumes the sample config and prints the planned merge order."""

import yaml
from pathlib import Path

config_path = Path("config/merge-plan.yaml")

with config_path.open() as fd:
    config = yaml.safe_load(fd)

print("Plan from", config_path)
print("Source:", config.get("source"))
print("Output:", config.get("output"))
print("Review notes:")
for item in config.get("review", []):
    print(" -", item.get("note"))
