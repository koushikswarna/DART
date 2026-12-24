<div align="center">

# DART

### Scaling a Shape Representation Across Anatomical Classes and Imaging Modalities

**International Conference on Learning Representations (ICLR), 2027**

Koushik Swarna¹, Pedro R. A. S. Bassi¹, Lam Ngo²˒³, Wenxuan Li¹,  
Jiancheng Yang²˒³, Alan Yuille¹, Zongwei Zhou¹˒⁴*

¹ Johns Hopkins University  
² ELLIS Institute Finland  
³ Aalto University  
⁴ Johns Hopkins Medicine

[![Paper](https://img.shields.io/badge/Paper-ICLR_2027-b31b1b)](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf)
[![Model](https://img.shields.io/badge/🤗_Hugging_Face-DART--Seg-yellow)](https://huggingface.co/koushikswarna/DART-Seg)
[![Dataset](https://img.shields.io/badge/🤗_Hugging_Face-Dataset-yellow)](https://huggingface.co/datasets/koushikswarna/alphahypothesis/tree/main)

**377 anatomical classes · 13 public benchmarks · 45,000 CT scans**

</div>

> [!IMPORTANT]
> DART-Seg pretrained weights and our main dataset are now available on Hugging Face. The DART diffusion model is coming soon!

## DART

Medical image segmentation models frequently produce anatomically inconsistent predictions, particularly for small organs, thin vessels, and complex anatomical structures.

Can anatomical shape knowledge be learned once and reused across patients, anatomical classes, segmentation models, and imaging modalities?

We introduce **Diffusion for Anatomical Reshaping with Text (DART)**, a text-conditioned 3D diffusion framework that learns a unified anatomical shape representation directly from segmentation probabilities.

Rather than relying on the original medical image, DART leverages anatomical descriptions and learned geometric information to refine segmentation predictions.

This enables anatomical knowledge to be transferred beyond individual structures and imaging modalities, reducing the need for additional manual annotations.

## Highlights

- **377 anatomical classes:** A unified shape representation scaled from 50 to 377 classes without collecting additional voxel-level annotations for correction training.
- **Cross-modality transfer:** Correction of MRI segmentation predictions using a CT-trained diffusion model without retraining.
- **Unseen lesion classes:** Successful correction of four lesion categories excluded from diffusion training.
- **13 public benchmarks:** Comprehensive evaluation across anatomical structures, datasets, and segmentation architectures.
- **Up to 10.4 Dice points:** Improvement in downstream segmentation through refined training annotations.
- **45,000 CT scans:** Large-scale application of anatomical refinement for dataset construction.
- **Efficient segmentation:** DART-Seg supports 286 anatomical structures and lesions with only 39.3 million parameters.

## Releases

| Resource | Description | Availability |
|---|---|---|
| Paper | ICLR 2027 publication | [Read paper](https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf) |
| DART-Seg | Text-prompted 3D CT segmentation model | [Hugging Face](https://huggingface.co/koushikswarna/DART-Seg) |
| Dataset | Large-scale anatomical and lesion segmentation resources | [Hugging Face](https://huggingface.co/datasets/koushikswarna/alphahypothesis/tree/main) |
| DART Diffusion | Text-conditioned anatomical shape correction model | Coming soon |

## DART Diffusion

DART learns anatomical geometry independently of medical image intensities.

Given a segmentation probability map and an anatomical description, the diffusion model refines the prediction using its learned shape representation.

The same representation supports:

- Anatomical segmentation correction
- Cross-class knowledge transfer
- Cross-modality generalization
- Correction of previously unseen lesion classes
- Automated annotation refinement
- Large-scale segmentation dataset construction

The diffusion model checkpoints and corresponding inference instructions will be released soon.

## DART-Seg

DART-Seg is an efficient, text-conditioned 3D CT segmentation model trained using anatomically refined annotations.

| Property | DART-Seg |
|---|---|
| Supported structures and lesions | 286 |
| Parameters | 39.3M |
| Input modality | CT |
| Input format | NIfTI |
| Prompt type | Text |
| Output | 3D segmentation masks |
| Hardware | CPU or GPU |

DART-Seg shares image features across multiple text prompts, enabling the segmentation of multiple anatomical structures from a single CT volume.

### Installation

```bash
pip install torch nibabel numpy scipy safetensors huggingface_hub
```

### Download pretrained weights

```bash
hf download koushikswarna/DART-Seg --local-dir DART-Seg
cd DART-Seg
```

### Quick start

Segment anatomical structures from your own CT scan:

```bash
python dart_seg.py \
    --image ct.nii.gz \
    --prompts liver "left kidney" spleen \
    --out predictions/
```

To display all supported anatomical prompts:

```bash
python dart_seg.py --list
```

> [!WARNING]
> Only request structures relevant to the input scan. Prompting for absent structures may produce false-positive predictions.

For additional instructions, model details, limitations, and licensing information, please refer to the [DART-Seg model card](https://huggingface.co/koushikswarna/DART-Seg).

## Dataset

Our main dataset is available on Hugging Face:

**[Access the dataset](https://huggingface.co/datasets/koushikswarna/alphahypothesis/tree/main)**

The dataset provides large-scale anatomical and lesion segmentation resources to support research in medical image analysis, segmentation, representation learning, and computational anatomy.

Please refer to the dataset card for available cases, anatomical class mappings, download instructions, and applicable data usage terms.

## Stay Tuned

- [x] Release paper
- [x] Release DART-Seg pretrained model
- [x] Release main dataset
- [ ] Release DART diffusion model
- [ ] Release diffusion inference instructions
- [ ] Release benchmark reproduction instructions

Subscribe to repository notifications to receive updates on future releases.

## Citation

If you find DART useful in your research, please cite:

```bibtex
@inproceedings{swarna2027dart,
  title     = {DART: Scaling a Shape Representation Across
               Anatomical Classes and Imaging Modalities},
  author    = {Swarna, Koushik and Bassi, Pedro R. A. S.
               and Ngo, Lam and Li, Wenxuan
               and Yang, Jiancheng and Yuille, Alan
               and Zhou, Zongwei},
  booktitle = {International Conference on Learning
               Representations},
  year      = {2027},
  url       = {https://www.cs.jhu.edu/~zongwei/publication/swarna2026dart.pdf}
}
```

## Contact

For questions, suggestions, or technical issues, please open a GitHub issue.

*Correspondence: Zongwei Zhou (zzhou82@jh.edu)*

## License

DART-Seg, the dataset, and future releases are subject to their respective licensing and data usage terms.

The models are intended for research use and are not validated for clinical decision-making.
