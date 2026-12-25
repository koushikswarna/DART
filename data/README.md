# DART Dataset

[![Dataset](https://img.shields.io/badge/Hugging_Face-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

Our main dataset provides large-scale anatomical
and lesion segmentation resources for 3D CT analysis.

## Dataset Overview

| Property | Description |
|---|---|
| Imaging modality | CT |
| Indexed cases | Approximately 20,500 |
| Anatomical and lesion classes | 286 |
| Image format | NIfTI |
| Annotation format | 3D segmentation masks |

## Download

The dataset and official download instructions
are available on Hugging Face:

https://huggingface.co/datasets/koushikswarna/alphahypothesis

Download the official dataset utility and metadata:

```bash
hf download koushikswarna/alphahypothesis \
    download_AlphaHypothesis.py \
    class_mapping.json \
    dataset_statistics.json \
    --repo-type dataset \
    --local-dir data/alphahypothesis
```

Consult the dataset card and download utility for
supported download options and storage requirements.

## Dataset Resources

- [Dataset card](https://huggingface.co/datasets/koushikswarna/alphahypothesis)
- [Class mapping](https://huggingface.co/datasets/koushikswarna/alphahypothesis/blob/main/class_mapping.json)
- [Dataset statistics](https://huggingface.co/datasets/koushikswarna/alphahypothesis/blob/main/dataset_statistics.json)
- [Download utility](https://huggingface.co/datasets/koushikswarna/alphahypothesis/blob/main/download_AlphaHypothesis.py)

## Data Usage

Please consult the Hugging Face dataset card for
applicable licensing, availability, and usage terms.
