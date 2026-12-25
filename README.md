# DART

### Diffusion for Anatomical Reshaping with Text

[![Paper](https://img.shields.io/badge/Paper-ICLR_2027-b31b1b)](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)
[![Model](https://img.shields.io/badge/Hugging_Face-DART--Seg-yellow)](https://huggingface.co/koushikswarna/DART-Seg)
[![Dataset](https://img.shields.io/badge/Hugging_Face-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

Subscribe to our mailing list: https://groups.google.com/u/2/g/bodymaps

We present DART (Diffusion for Anatomical Reshaping with Text), a unified 3D anatomical shape representation spanning 377 anatomical classes. DART learns anatomical geometry from segmentation probabilities and textual descriptions, enabling segmentation refinement across anatomical classes, segmentation models, and imaging modalities without requiring the original medical images.

Using anatomically refined annotations, we also develop DART-Seg, an efficient text-prompted 3D CT segmentation model supporting 286 anatomical structures and lesions with only 39 million parameters.

> [!IMPORTANT]
> DART-Seg pretrained weights and our main dataset are available on Hugging Face. The DART diffusion model and an additional **25,000 annotated CT scans** are coming soon!

## Paper

**[DART: Scaling a Shape Representation Across Anatomical Classes and Imaging Modalities](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)**

Koushik Swarna¹, Pedro R. A. S. Bassi¹, Lam Ngo²˒³, Wenxuan Li¹, Jiancheng Yang²˒³, Alan Yuille¹, Zongwei Zhou¹˒⁴*

¹ Johns Hopkins University, ² ELLIS Institute Finland, ³ Aalto University, ⁴ Johns Hopkins Medicine

**International Conference on Learning Representations (ICLR) 2027**

[Paper](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf) | [Models](https://huggingface.co/koushikswarna/DART-Seg) | [Dataset](https://huggingface.co/datasets/koushikswarna/alphahypothesis)

★ We maintain a document for [Frequently Asked Questions](document/FAQ.md).

★ The complete list of 286 supported DART-Seg prompts is available [here](prompts.txt).

## Dataset

Our main dataset comprises 20,502 indexed CT volumes originating from CancerVerse, covering 286 anatomical and pathological classes and representing approximately 5.86 million expected individual segmentation masks generated using DART-Seg.

| Property | Description |
|---|---|
| Indexed CT volumes | 20,502 |
| Anatomical and pathological classes | 286 |
| Expected individual segmentation masks | 5,863,572 |
| Annotation type | Voxel-wise 3D segmentation |
| Annotation method | Automated |
| Source imaging dataset | CancerVerse |

**[Download the dataset on Hugging Face](https://huggingface.co/datasets/koushikswarna/alphahypothesis)**

Instructions for downloading the complete dataset, individual cases, selected anatomical structures, and combined segmentation maps are provided [here](data/README.md).

> [!NOTE]
> We are preparing the release of an additional 25,000 annotated CT scans, expanding our dataset to over 45,000 CT volumes. Stay tuned!

## DART Models

| Model | Task | Classes | Parameters | Download |
|---|---|---:|---:|---|
| DART Diffusion | Anatomical shape correction | 377 | — | Coming soon |
| DART-Seg | Text-prompted CT segmentation | 286 | 39M | [Hugging Face](https://huggingface.co/koushikswarna/DART-Seg) |

> [!NOTE]
> We will release the DART diffusion model checkpoints and corresponding inference instructions soon. Stay tuned!

### DART-Seg: Direct Inference

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Perform segmentation on your own CT volume:

```bash
python direct_inference/infer.py \
    --image ct.nii.gz \
    --prompts liver "left kidney" spleen \
    --out preds/
```

The pretrained weights and supporting model files are automatically downloaded from Hugging Face.

Examples of direct inference, supported prompts, optional postprocessing, and Python API usage are available [here](direct_inference/README.md).

## Stay Tuned

- [x] Release paper
- [x] Release DART-Seg pretrained model
- [x] Release main dataset (20,502 CT scans)
- [x] Release direct inference instructions
- [ ] Release additional 25,000 annotated CT scans
- [ ] Release DART diffusion model
- [ ] Release diffusion inference instructions

## Citation

Please cite the following paper if you find our work helpful.

```bibtex
@inproceedings{swarna2027dart,
  title={DART: Scaling a Shape Representation Across Anatomical Classes and Imaging Modalities},
  author={Swarna, Koushik and Bassi, Pedro R. A. S. and Ngo, Lam and Li, Wenxuan and Yang, Jiancheng and Yuille, Alan and Zhou, Zongwei},
  booktitle={The Fifteenth International Conference on Learning Representations},
  year={2027},
  url={https://arxiv.org/abs/2610.27605}
}
```

## Acknowledgement

The original CT volumes in our released dataset originate from CancerVerse, developed by the BodyMaps team.

## Contact

For questions, suggestions, and technical issues, please open a GitHub issue.

*Correspondence: Zongwei Zhou (zzhou82@jh.edu)*

## License

DART-Seg pretrained weights are released under CC BY-NC-SA 4.0. Please refer to the respective model and dataset cards for their applicable usage terms.

The models and dataset are intended for research use and are not validated for clinical decision-making.
