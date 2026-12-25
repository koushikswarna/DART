# DART

### Diffusion for Anatomical Reshaping with Text

[![Paper](https://img.shields.io/badge/Paper-ICLR_2027-b31b1b)](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)
[![Model](https://img.shields.io/badge/Hugging_Face-DART--Seg-yellow)](https://huggingface.co/koushikswarna/DART-Seg)
[![Dataset](https://img.shields.io/badge/Hugging_Face-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

Subscribe to our mailing list: https://groups.google.com/u/2/g/bodymaps

We present DART (Diffusion for Anatomical Reshaping with Text), a unified 3D anatomical shape representation spanning 377 anatomical classes. DART learns anatomical geometry from segmentation probabilities and textual descriptions, enabling segmentation refinement across anatomical classes, segmentation models, and imaging modalities without requiring the original medical images.

Using anatomically refined annotations, we also develop DART-Seg, an efficient text-prompted 3D CT segmentation model supporting 286 anatomical structures and lesions with only 39 million parameters.

> [!IMPORTANT]
> DART-Seg pretrained weights and our main dataset are available on Hugging Face. The DART diffusion model is coming soon!

## Paper

**[DART: Scaling a Shape Representation Across Anatomical Classes and Imaging Modalities](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)**

Koushik Swarna¹, Pedro R. A. S. Bassi¹, Lam Ngo²˒³, Wenxuan Li¹, Jiancheng Yang²˒³, Alan Yuille¹, Zongwei Zhou¹˒⁴*

¹ Johns Hopkins University, ² ELLIS Institute Finland, ³ Aalto University, ⁴ Johns Hopkins Medicine

**International Conference on Learning Representations (ICLR) 2027**

[Paper](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf) | [Models](https://huggingface.co/koushikswarna/DART-Seg) | [Dataset](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

## Dataset

Our main dataset comprises 20,502 indexed CT volumes originating from CancerVerse, with automated annotations covering 286 anatomical and pathological classes, representing approximately 5.86 million expected individual segmentation masks.

| Property | Description |
|---|---|
| CT volumes | 20,502 |
| Anatomical and pathological classes | 286 |
| Expected individual segmentation masks | 5,863,572 |
| Annotation type | Voxel-wise 3D segmentation |
| Annotation method | Automated using DART-Seg |
| File format | NIfTI |
| Source imaging dataset | CancerVerse |

**[Download the dataset on Hugging Face](https://huggingface.co/datasets/koushikswarna/alphahypothesis)**

Instructions for downloading the entire dataset, individual cases, selected anatomical structures, and combined segmentation maps are available [here](data/README.md).

> [!NOTE]
> The annotations are automatically generated and should not be interpreted as expert-annotated ground truth. Full file-level completeness verification is pending.

## DART Models

| Model | Task | Classes | Parameters | Download |
|---|---|---:|---:|---|
| DART Diffusion | Anatomical shape correction | 377 | — | Coming soon |
| DART-Seg | Text-prompted CT segmentation | 286 | 39M | [Hugging Face](https://huggingface.co/koushikswarna/DART-Seg) |

> [!NOTE]
> We will release DART diffusion checkpoints and corresponding inference instructions soon. Stay tuned!

### DART-Seg

DART-Seg supports text-prompted segmentation of 286 anatomical structures and lesions in 3D CT volumes. Multiple anatomical structures can be segmented using shared image features and precomputed text embeddings.

#### Installation

```bash
pip install -r requirements.txt
```

#### Direct inference on your own CT volumes

```bash
python direct_inference/infer.py \
    --image ct.nii.gz \
    --prompts liver "left kidney" spleen \
    --out preds/
```

The model weights and supporting files are automatically downloaded from Hugging Face on the first run.

#### Supported anatomical structures

```bash
python direct_inference/infer.py --list
```

#### Optional postprocessing

```bash
python direct_inference/postprocess.py \
    --input preds/ \
    --out preds_cleaned/ \
    --min-voxels 3000
```

> [!WARNING]
> Only prompt for structures relevant to the input scan. Prompting for absent structures may produce false-positive segmentations. Optional component filtering may remove genuine small structures or lesions.

Further inference instructions, Python API examples, and model specifications are provided [here](direct_inference/README.md).

## Stay Tuned

- [x] Release paper
- [x] Release DART-Seg pretrained model
- [x] Release main dataset
- [x] Release DART-Seg direct inference instructions
- [ ] Release DART diffusion model
- [ ] Release diffusion inference instructions
- [ ] Release benchmark reproduction code

## Citation

Please cite the following paper if you find our work helpful.

```bibtex
@inproceedings{swarna2027dart,
  title={DART: Scaling a Shape Representation Across Anatomical Classes and Imaging Modalities},
  author={Swarna, Koushik and Bassi, Pedro R. A. S. and Ngo, Lam and Li, Wenxuan and Yang, Jiancheng and Yuille, Alan and Zhou, Zongwei},
  booktitle={The Fifteenth International Conference on Learning Representations},
  year={2027},
  url={https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf}
}
```

## Acknowledgement

The original CT volumes in our released dataset originate from CancerVerse, developed by the BodyMaps team.

## Contact

For technical questions, suggestions, or requests, please open a GitHub issue.


## License

The pretrained DART-Seg model is released under CC BY-NC-SA 4.0. Please refer to the corresponding model and dataset cards for their applicable usage terms.

DART-Seg and the dataset are intended for research use and are not validated for clinical decision-making.
