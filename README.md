# DART

### Diffusion for Anatomical Reshaping with Text

[![Paper](https://img.shields.io/badge/Paper-ICLR_2027-b31b1b)](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)
[![Model](https://img.shields.io/badge/🤗-DART--Seg-yellow)](https://huggingface.co/koushikswarna/DART-Seg)
[![Dataset](https://img.shields.io/badge/🤗-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis/tree/main)

Subscribe us: https://groups.google.com/u/2/g/bodymaps

We present DART (Diffusion for Anatomical Reshaping with Text), a unified 3D anatomical shape representation spanning 377 anatomical classes. DART learns from segmentation probabilities and anatomical descriptions, enabling segmentation correction across anatomical classes, segmentation models, and imaging modalities without requiring the original medical images.

Using DART, we develop anatomically refined annotations at scale and train DART-Seg, an efficient text-prompted segmentation model supporting 286 anatomical structures and lesions.

## Paper

**[DART: Scaling a Shape Representation Across Anatomical Classes and Imaging Modalities](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)**

Koushik Swarna¹, Pedro R. A. S. Bassi¹, Lam Ngo²˒³, Wenxuan Li¹, Jiancheng Yang²˒³, Alan Yuille¹, Zongwei Zhou¹˒⁴*

¹ Johns Hopkins University, ² ELLIS Institute Finland, ³ Aalto University, ⁴ Johns Hopkins Medicine

**International Conference on Learning Representations (ICLR) 2027**

[![Paper](https://img.shields.io/badge/PDF-Paper-red)](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)
[![Model](https://img.shields.io/badge/🤗-Model-yellow)](https://huggingface.co/koushikswarna/DART-Seg)
[![Dataset](https://img.shields.io/badge/🤗-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

## Dataset

Our main dataset is available on Hugging Face:

https://huggingface.co/datasets/koushikswarna/alphahypothesis

The dataset provides large-scale anatomical and lesion annotations for developing and evaluating 3D medical image segmentation models.

Please refer to the dataset card for class mappings, download instructions, and dataset statistics.

## DART Models

| Model | Task | Classes | Download |
|---|---|---:|---|
| DART Diffusion | Anatomical shape correction | 377 | Coming soon |
| DART-Seg | Text-prompted CT segmentation | 286 | [Hugging Face](https://huggingface.co/koushikswarna/DART-Seg) |

> [!NOTE]
> We will release the DART diffusion model and corresponding inference instructions soon. Stay tuned!

### DART-Seg

DART-Seg is a 39.3M-parameter text-prompted 3D segmentation model supporting 286 anatomical structures and lesions.

**Installation**

```bash
pip install torch nibabel numpy scipy safetensors huggingface_hub
hf download koushikswarna/DART-Seg --local-dir DART-Seg
cd DART-Seg
```

**Direct inference on your own CT volumes**

```bash
python dart_seg.py --image ct.nii.gz \
    --prompts liver "left kidney" spleen \
    --out predictions/
```

To view all supported prompts:

```bash
python dart_seg.py --list
```

Additional instructions are available in the [DART-Seg model card](https://huggingface.co/koushikswarna/DART-Seg).
Examples of performing direct inference on CT volumes
using DART-Seg are available [here](direct_inference/README.md).

## Stay Tuned

- [x] Release paper
- [x] Release DART-Seg pretrained model
- [x] Release main dataset
- [ ] Release DART diffusion model
- [ ] Release benchmark reproduction code

## Citation

Please cite the following paper if you find our work helpful.

```bibtex
@inproceedings{swarna2027dart,
  title={DART: Scaling a Shape Representation Across
         Anatomical Classes and Imaging Modalities},
  author={Swarna, Koushik and Bassi, Pedro R. A. S.
          and Ngo, Lam and Li, Wenxuan
          and Yang, Jiancheng and Yuille, Alan
          and Zhou, Zongwei},
  booktitle={The Fifteenth International Conference on
             Learning Representations},
  year={2027},
  url={https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf}
}
```

## Contact

For questions and suggestions, please open a GitHub issue.

Correspondence: Zongwei Zhou (zzhou82@jh.edu)
