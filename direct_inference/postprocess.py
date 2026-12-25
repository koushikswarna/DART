import argparse
from pathlib import Path

import nibabel as nib
import numpy as np
from scipy import ndimage


def main():
    parser = argparse.ArgumentParser(
        description="Optional DART-Seg mask postprocessing"
    )

    parser.add_argument("--input", default="preds")
    parser.add_argument("--out", default="preds_cleaned")
    parser.add_argument("--min-voxels", type=int, default=3000)

    args = parser.parse_args()

    if args.min_voxels < 0:
        parser.error("--min-voxels must be nonnegative")

    input_dir = Path(args.input)
    output_dir = Path(args.out)

    if input_dir.resolve() == output_dir.resolve():
        parser.error("Input and output directories must differ")

    output_dir.mkdir(parents=True, exist_ok=True)

    structure = ndimage.generate_binary_structure(3, 3)
    files = sorted(input_dir.glob("*.nii.gz"))

    if not files:
        raise SystemExit(
            f"No NIfTI masks found in {input_dir.resolve()}"
        )

    for path in files:
        img = nib.load(str(path))
        mask = np.asarray(img.dataobj) > 0

        if mask.ndim != 3:
            print(f"Skipping non-3D mask: {path.name}")
            continue

        components, _ = ndimage.label(
            mask,
            structure=structure,
        )

        sizes = np.bincount(components.ravel())

        keep = np.flatnonzero(sizes > args.min_voxels)
        keep = keep[keep != 0]

        cleaned = np.isin(
            components, keep
        ).astype(np.uint8)

        header = img.header.copy()
        header.set_data_dtype(np.uint8)

        nib.save(
            nib.Nifti1Image(
                cleaned,
                img.affine,
                header,
            ),
            str(output_dir / path.name),
        )

        print(
            f"{path.name}: "
            f"{int(mask.sum()):,} -> "
            f"{int(cleaned.sum()):,} voxels"
        )

    print(f"Results saved to {output_dir.resolve()}")


if __name__ == "__main__":
    main()
