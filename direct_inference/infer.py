import argparse
import subprocess
import sys
from pathlib import Path

from huggingface_hub import snapshot_download

MODEL_ID = "koushikswarna/DART-Seg"

MODEL_FILES = [
    "dart_seg.py",
    "model.safetensors",
    "config.json",
    "prompts.txt",
    "text_bank.npz",
]


def main():
    parser = argparse.ArgumentParser(
        description="DART-Seg: Text-prompted 3D CT segmentation"
    )

    parser.add_argument("--image", type=str)
    parser.add_argument("--prompts", nargs="+")
    parser.add_argument("--out", default="preds")
    parser.add_argument("--list", action="store_true")

    args = parser.parse_args()

    if not args.list:
        if not args.image or not args.prompts:
            parser.error("--image and --prompts are required")

        if not Path(args.image).is_file():
            parser.error(f"Input image not found: {args.image}")

    model_dir = Path(
        snapshot_download(
            repo_id=MODEL_ID,
            allow_patterns=MODEL_FILES,
        )
    ).resolve()

    command = [
        sys.executable,
        str(model_dir / "dart_seg.py"),
    ]

    if args.list:
        command.append("--list")
    else:
        command.extend([
            "--image",
            str(Path(args.image).resolve()),
            "--prompts",
            *args.prompts,
            "--out",
            str(Path(args.out).resolve()),
        ])

    subprocess.run(
        command,
        cwd=model_dir,
        check=True,
    )


if __name__ == "__main__":
    main()
