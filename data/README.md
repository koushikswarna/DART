# DART Dataset

[![Paper](https://img.shields.io/badge/Paper-ICLR_2027-b31b1b)](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)
[![Dataset](https://img.shields.io/badge/Hugging_Face-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

Our main dataset comprises 20,502 indexed CT volumes originating from CancerVerse, with automated volumetric segmentations covering 286 anatomical and pathological classes.

The dataset supports research in large-scale anatomical segmentation, tumor segmentation, anatomical representation learning, and medical imaging foundation models.

## Dataset Overview

| Property | Description |
|---|---|
| Imaging modality | CT |
| Indexed CT volumes | 20,502 |
| Segmentation classes | 286 |
| Expected individual masks | 5,863,572 |
| Annotation type | Voxel-wise 3D segmentation |
| Annotation method | Automated using DART-Seg |
| File format | NIfTI (.nii.gz) |
| Source imaging dataset | CancerVerse |

**[Access the dataset on Hugging Face](https://huggingface.co/datasets/koushikswarna/alphahypothesis)**

## Download

Install the required dependencies and download the official dataset utility:

```bash
pip install -U huggingface_hub hf_xet pyarrow
mkdir -p AlphaHypothesis && cd AlphaHypothesis
hf download koushikswarna/alphahypothesis download_AlphaHypothesis.py --repo-type dataset --local-dir .
```

### Download 15 complete cases

```bash
python download_AlphaHypothesis.py \
    --limit 15 \
    --output .
```

### Download the entire dataset

```bash
python download_AlphaHypothesis.py --output .
```

> [!IMPORTANT]
> The complete dataset requires several terabytes of available storage. Interrupted downloads can be resumed by rerunning the same command.

## Download Options

| Option | Description |
|---|---|
| Default | CT volume, all individual masks, and combined label map |
| `--mask-only` | Individual masks and combined label map |
| `--ct-only` | Original CT volumes only |
| `--combined-only` | CT volume and combined label map |
| `--organ liver pancreas` | CT volume and selected anatomical masks |
| `--limit 100` | Download the first 100 cases |
| `--case CV_00000001` | Download a specific case |
| `--output ./data` | Specify the destination directory |

### Download selected anatomical structures

```bash
python download_AlphaHypothesis.py \
    --organ liver pancreas \
    --limit 100 \
    --output .
```

### Download a specific case

```bash
python download_AlphaHypothesis.py \
    --case CV_00000001 \
    --output .
```

### Download combined segmentation maps

```bash
python download_AlphaHypothesis.py \
    --combined-only \
    --limit 100 \
    --output .
```

### Download original CT volumes only

```bash
python download_AlphaHypothesis.py \
    --ct-only \
    --limit 100 \
    --output .
```

## Dataset Structure

Each indexed case is organized into a directory containing the original CT volume, combined segmentation map, and individual segmentation masks.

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
│   ├── ct.nii.gz
│   ├── combined_labels.nii.gz
│   └── segmentations/
│       └── ...
└── ...
```

## Annotations

Annotations cover multiple anatomical regions and organ systems, including abdominal organs, thoracic organs, blood vessels, muscles, skeletal structures, dental structures, and lesions.

Individual segmentation masks preserve overlapping anatomical structures.

Combined label maps use unsigned 16-bit integer encoding, with background assigned label 0. Overlapping structures are resolved using an alphabetical-first-wins policy.

## Dataset Resources

- [Dataset card](https://huggingface.co/datasets/koushikswarna/alphahypothesis)
- [Class mapping](https://huggingface.co/datasets/koushikswarna/alphahypothesis/blob/main/class_mapping.json)
- [Dataset statistics](https://huggingface.co/datasets/koushikswarna/alphahypothesis/blob/main/dataset_statistics.json)
- [Download utility](https://huggingface.co/datasets/koushikswarna/alphahypothesis/blob/main/download_AlphaHypothesis.py)
- [DART-Seg supported prompts](../prompts.txt)
- [DART-Seg pretrained model](https://huggingface.co/koushikswarna/DART-Seg)

## Verification Status

The dataset repository contains an index of 20,502 CT case directories.

The expected mask count represents 286 classes per indexed case. Full file-level completeness and integrity verification remain pending.

All segmentation annotations are automatically generated using DART-Seg and should not be interpreted as expert-annotated ground truth.

## Intended Use

The dataset is intended to support medical imaging research, including:

- Multi-organ segmentation
- Tumor and lesion segmentation
- Anatomical representation learning
- Medical imaging foundation models
- Automated annotation refinement

The dataset has not been validated for clinical diagnosis or treatment decisions.

## Acknowledgement

The original CT volumes are derived from CancerVerse, developed by the BodyMaps team.

Users should acknowledge the original dataset and comply with its applicable data usage and redistribution terms.

## Citation

Please cite our [ICLR 2027 paper](../README.md#citation) if you find these resources helpful.
