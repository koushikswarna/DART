# DART Dataset

[![Dataset](https://img.shields.io/badge/Hugging_Face-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

Our main dataset comprises 20,502 indexed CT volumes
from CancerVerse, covering 286 anatomical and pathological
classes and approximately 5.86 million expected
individual segmentation masks.

Annotations are automatically generated using DART-Seg.

## Download

```bash
pip install -U huggingface_hub hf_xet pyarrow
mkdir -p AlphaHypothesis && cd AlphaHypothesis
hf download koushikswarna/alphahypothesis download_AlphaHypothesis.py --repo-type dataset --local-dir .
```

### Download 15 complete cases

```bash
python download_AlphaHypothesis.py --limit 15 --output .
```

### Download the entire dataset

```bash
python download_AlphaHypothesis.py --output .
```

> [!IMPORTANT]
> The complete dataset requires several terabytes of storage.
> Interrupted downloads can be resumed by rerunning the same
> command.

## Download Options

| Option | Description |
|---|---|
| Default | CT, individual masks, and combined labels |
| `--mask-only` | Individual masks and combined labels |
| `--ct-only` | CT volumes only |
| `--combined-only` | CT volumes and combined label maps |
| `--organ liver pancreas` | CT volumes and selected masks |
| `--limit 100` | Download the first 100 cases |
| `--case CV_00000001` | Download a specific case |
| `--output ./data` | Specify output directory |

### Download selected organs

```bash
python download_AlphaHypothesis.py \
    --organ liver pancreas \
    --limit 100 \
    --output .
```

### Download combined labels

```bash
python download_AlphaHypothesis.py \
    --combined-only \
    --limit 100 \
    --output .
```

## Dataset Structure

```text
AlphaHypothesis/
├── class_mapping.json
├── CV_00000001/
│   ├── ct.nii.gz
│   ├── combined_labels.nii.gz
│   └── segmentations/
│       ├── liver.nii.gz
│       ├── spleen.nii.gz
│       ├── pancreas.nii.gz
│       ├── aorta.nii.gz
│       └── ...
├── CV_00000002/
└── ...
```

## Annotations

Individual masks preserve overlapping anatomical structures.
Combined label maps use unsigned 16-bit integer encoding,
with background assigned label 0.

The full anatomical vocabulary is available in
[class_mapping.json](https://huggingface.co/datasets/koushikswarna/alphahypothesis/blob/main/class_mapping.json).

Annotations are automatically generated and should not
be interpreted as expert-annotated ground truth.
Full file-level completeness verification is pending.

## Acknowledgement

The original CT volumes originate from CancerVerse,
developed by the BodyMaps team. Users should acknowledge
the original dataset and follow its applicable data usage terms.
