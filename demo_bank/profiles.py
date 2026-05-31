import json
from pathlib import Path


def export_profile(export_dir, username, profile):
    if "/" in username or ".." in username:
        raise ValueError("username cannot contain path segments")

    output_dir = Path(export_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{username}.json"
    output_path.write_text(json.dumps(profile, indent=2), encoding="utf8")
    return output_path
