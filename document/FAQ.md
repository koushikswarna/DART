# Frequently Asked Questions

## General

### What is the difference between DART and DART-Seg?

DART is a text-conditioned 3D diffusion model that
learns anatomical shape representations and refines
existing segmentation predictions.

DART-Seg is a text-prompted medical image segmentation
model trained using anatomically refined annotations.
It directly segments anatomical structures from CT volumes.

### How many anatomical structures are supported?

DART Diffusion supports 377 anatomical classes.

DART-Seg supports 286 anatomical and pathological
classes, including organs, blood vessels, muscles,
bones, dental structures, and lesions.

The complete DART-Seg vocabulary is available
in [prompts.txt](../prompts.txt).

### Is DART Diffusion available?

The DART diffusion model will be released soon.
DART-Seg pretrained weights are currently available.

## DART-Seg

### Can I segment multiple structures simultaneously?

Yes. DART-Seg shares image features across text
queries, allowing multiple structures to be segmented
without independently encoding the CT volume for each prompt.

```bash
python direct_inference/infer.py \
    --image ct.nii.gz \
    --prompts liver pancreas spleen \
    --out preds/
```

### Can I use arbitrary text prompts?

The current DART-Seg release supports the predefined
prompts provided in [prompts.txt](../prompts.txt).

Arbitrary anatomical descriptions and unsupported
classes are not guaranteed to work.

### Can DART-Seg detect whether a structure is present?

DART-Seg may generate false-positive masks when
prompted for anatomically absent structures or lesions.

Only request structures relevant to the input scan.
DART-Seg should not be used as a standalone
clinical disease detection system.

### Does DART-Seg support MRI?

The current DART-Seg release is designed for CT.

The DART paper demonstrates cross-modality
segmentation correction on MRI using DART Diffusion.
This is distinct from direct MRI segmentation
with DART-Seg.

### Do I need a large language model during inference?

No. Text embeddings are precomputed using
Qwen3-Embedding-4B and distributed with the
DART-Seg pretrained model.

### Can I run DART-Seg without a GPU?

Yes. DART-Seg supports CPU and GPU inference.
CPU inference may take several minutes per CT volume.

### What input format is supported?

DART-Seg accepts 3D CT volumes in NIfTI format
(.nii or .nii.gz).

The model processes images at 2 mm spacing
using a 64 × 64 × 64 sliding window.

### How do I remove disconnected segmentation fragments?

Optional connected-component filtering is available:

```bash
python direct_inference/postprocess.py \
    --input preds/ \
    --out preds_cleaned/ \
    --min-voxels 3000
```

Filtering may remove genuine small anatomical structures
or lesions. Choose a threshold appropriate for
your research application.

### Why do some small structures have lower accuracy?

Very small structures, including teeth, small blood
vessels, and inner-ear structures, may be more difficult
to segment at the model's 2 mm inference resolution.

## Dataset

### How large is the released dataset?

The current dataset indexes 20,502 CT volumes
from CancerVerse, covering 286 anatomical and
pathological classes.

### Are the annotations manually created?

No. The annotations are automatically generated
using DART-Seg and should not be interpreted
as expert-annotated ground truth.

Full file-level completeness verification is pending.

### Can I download only specific organs or cases?

Yes. The official dataset downloader supports
individual cases, selected organs, combined label maps,
and CT-only or mask-only downloads.

See our [dataset documentation](../data/README.md).

### Can I resume an interrupted download?

Yes. Rerun the original download command.
The official downloader checks previously downloaded files
against recorded file sizes.

### Are overlapping anatomical structures preserved?

Individual segmentation masks preserve overlapping
structures.

Combined label maps resolve overlaps using the
dataset's alphabetical-first-wins policy.

## Usage and Licensing

### Can I use DART-Seg for clinical diagnosis?

No. DART-Seg is intended for research purposes
and has not been validated for clinical decision-making.

### What is the license of DART-Seg?

The pretrained DART-Seg model is released under
CC BY-NC-SA 4.0.

Please consult the [model card](https://huggingface.co/koushikswarna/DART-Seg)
and [dataset card](https://huggingface.co/datasets/koushikswarna/alphahypothesis)
for their respective usage terms.

### How can I report a problem or request a feature?

Please open an issue on the DART GitHub repository.
Include the model version, operating system,
relevant prompts, and error messages.

Do not upload identifiable patient information
or private medical images to public GitHub issues.
