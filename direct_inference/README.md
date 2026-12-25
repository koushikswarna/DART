# Direct Inference with DART-Seg

[![Model](https://img.shields.io/badge/Hugging_Face-DART--Seg-yellow)](https://huggingface.co/koushikswarna/DART-Seg)

DART-Seg is a text-prompted 3D CT segmentation model
supporting 286 anatomical structures and lesions
with 39M parameters.

## Installation

From the root of the DART repository:

```bash
pip install -r requirements.txt
```

## Quick Start

```bash
python direct_inference/infer.py \
    --image ct.nii.gz \
    --prompts liver "left kidney" spleen \
    --out preds/
```

The pretrained weights and supporting model files are
automatically downloaded from Hugging Face on the first run.

> [!WARNING]
> Only request structures relevant to the input scan.
> Prompting for anatomically absent structures may
> produce false-positive segmentations.

## Supported Prompts

```bash
python direct_inference/infer.py --list
```

## Optional Postprocessing

To remove disconnected components containing
3,000 voxels or fewer:

```bash
python direct_inference/postprocess.py \
    --input preds/ \
    --out preds_cleaned/ \
    --min-voxels 3000
```

> [!NOTE]
> Component filtering may remove genuine small structures
> or lesions. Select a threshold appropriate for the task.

## Python API

Alternatively, download the original model implementation:

```bash
hf download koushikswarna/DART-Seg --local-dir DART-Seg
cd DART-Seg
```

```python
from dart_seg import DartSeg

seg = DartSeg.from_pretrained("koushikswarna/DART-Seg")

masks, affine = seg.predict_file(
    "ct.nii.gz",
    ["liver", "pancreas"]
)
```

## Model Specifications

| Property | Value |
|---|---|
| Parameters | 39M |
| Supported classes | 286 |
| Input | 3D CT, NIfTI |
| Inference spacing | 2 mm |
| Sliding window | 64 × 64 × 64 |
| Image encoder | Residual 3D U-Net |
| Text embeddings | Qwen3-Embedding-4B |
| Hardware | CPU or GPU |

Text embeddings are precomputed. A separate language
model is not required during inference.

## Limitations

DART-Seg is intended for research use only.
It is not validated for clinical decision-making.
Small anatomical structures may be more challenging
to segment at the model's inference resolution.

## Model License

The pretrained DART-Seg model is released under
CC BY-NC-SA 4.0.

[Visit the official model card](https://huggingface.co/koushikswarna/DART-Seg).
