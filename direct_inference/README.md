# DART-Seg: Direct Inference

[![Paper](https://img.shields.io/badge/Paper-ICLR_2027-b31b1b)](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)
[![Model](https://img.shields.io/badge/Hugging_Face-DART--Seg-yellow)](https://huggingface.co/koushikswarna/DART-Seg)

DART-Seg is an efficient text-prompted 3D CT segmentation model supporting 286 anatomical structures and lesions with only 39 million parameters.

## Model Specifications

| Property | Description |
|---|---|
| Parameters | 39M |
| Supported prompts | 286 |
| Input modality | CT |
| Input format | NIfTI |
| Image encoder | Residual 3D U-Net |
| Text embeddings | Qwen3-Embedding-4B |
| Inference spacing | 2 mm |
| Sliding window | 64 × 64 × 64 |
| Hardware | CPU or GPU |

Text embeddings are precomputed and distributed with the pretrained model. A separate language model is not required during inference.

## Installation

Run the following commands from the root of the DART repository.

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

The inference script automatically downloads the pretrained model and necessary supporting files from Hugging Face.

Segmentation predictions are saved as NIfTI masks in the specified output directory.

> [!WARNING]
> Only prompt for structures relevant to the input scan. Requesting unnecessary or anatomically absent structures may produce false-positive segmentations.

## Supported Prompts

The full vocabulary of 286 anatomical structures and lesions is provided in [prompts.txt](../prompts.txt).

To list all supported prompts:

```bash
python direct_inference/infer.py --list
```

### Example Applications

| Application | Example prompts |
|---|---|
| Abdominal segmentation | liver, spleen, pancreas |
| Kidney segmentation | left kidney, right kidney |
| Tumor segmentation | pancreatic tumor, kidney tumor, liver tumor |
| Pulmonary segmentation | left lung, right lung |
| Brain segmentation | brain, brainstem, hippocampus |
| Vascular segmentation | aorta, inferior vena cava |
| Skeletal segmentation | skull, sternum, sacrum |

Use the exact supported prompt names. Prompts containing spaces must be enclosed in quotation marks.

## Optional Postprocessing

DART-Seg may produce disconnected segmentation fragments. Optional connected-component filtering can remove components containing a specified number of voxels or fewer.

```bash
python direct_inference/postprocess.py \
    --input preds/ \
    --out preds_cleaned/ \
    --min-voxels 3000
```

### Postprocessing Arguments

| Argument | Description | Default |
|---|---|---|
| `--input` | Input segmentation directory | preds/ |
| `--out` | Output segmentation directory | preds_cleaned/ |
| `--min-voxels` | Component removal threshold | 3000 |

> [!NOTE]
> Component filtering may remove genuine small anatomical structures or lesions. Select the threshold according to the research task.

## Manual Model Download

Alternatively, download the original model implementation directly from Hugging Face:

```bash
hf download koushikswarna/DART-Seg --local-dir DART-Seg
cd DART-Seg
```

Run inference:

```bash
python dart_seg.py \
    --image ct.nii.gz \
    --prompts liver "left kidney" spleen \
    --out preds/
```

The downloaded model includes:

```text
DART-Seg/
├── dart_seg.py
├── model.safetensors
├── config.json
├── prompts.txt
└── text_bank.npz
```

Use `hf download` rather than a standard Git clone to ensure the Xet-hosted model weights are downloaded correctly.

## Python API

Run the following code from within the downloaded DART-Seg directory:

```python
from dart_seg import DartSeg

seg = DartSeg.from_pretrained("koushikswarna/DART-Seg")

masks, affine = seg.predict_file(
    "ct.nii.gz",
    ["liver", "pancreas"]
)
```

## Limitations

- DART-Seg is intended for CT segmentation.
- Anatomically absent prompts may produce false-positive masks.
- Very small anatomical structures may be challenging to segment at 2 mm spacing.
- The model has not been validated for clinical decision-making.

For additional information, see our [Frequently Asked Questions](../document/FAQ.md).

## Model License

The pretrained DART-Seg model is released under CC BY-NC-SA 4.0.

Additional information is available in the official [Hugging Face model card](https://huggingface.co/koushikswarna/DART-Seg).

## Citation

Please cite our [ICLR 2027 paper](../README.md#citation) if you find DART-Seg useful in your research.
