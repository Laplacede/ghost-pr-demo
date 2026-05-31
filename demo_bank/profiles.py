import json
from pathlib import Path


def export_profile(export_dir, username, profile):
    output_path = Path(export_dir) / f"{username}.json"
    output_path.write_text(json.dumps(profile, indent=2), encoding="utf8")
    return output_path
