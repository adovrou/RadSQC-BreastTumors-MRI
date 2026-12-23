# Radiomics-Based Model for Segmentation Quality Control of Breast Tumors Reflecting Expert Perception: A Multi-Centric DCE-MRI Study

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0)

Official code repository for the article:

> **"Radiomics-Based Model for Segmentation Quality Control of Breast Tumors Reflecting Expert Perception: A Multi-Centric DCE-MRI Study"**  
> _Cancers_ **2026**, _18_(24), 4100  
> [Paper (MDPI)](https://www.mdpi.com/2072-6694/18/24/4100) | [DOI: 10.3390/cancers18244100](https://doi.org/10.3390/cancers18244100)

## 📝 Description

This repository provides a standalone, **method- and model-agnostic** radiomics-based quality control (QC) model that predicts the quality (**high** vs. **low**) of breast tumor segmentations reflecting expert perception in dynamic contrast-enhanced (DCE) MRI data.

Unlike conventional approaches that embed QC modules inside segmentation networks or infer quality implicitly from segmentation metrics, this model operates without access to the underlying segmentation network's parameters and directly classifies segmentations as high or low quality to reflect expert clinical perception. Radiomic features extracted from the tumoral region are used to identify discrepancies such as the inclusion of non-tumoral tissue, supporting automated segmentation quality filtering, accurate tumor volume quantification for treatment planning and monitoring, and reliable downstream quantitative analyses.

🏷️ **Keywords:** breast tumor segmentation; DCE-MRI; radiomics; segmentation quality control; expert perception modeling; trustworthy AI

## 📊 Study Overview & Key Results

Machine learning classifiers were trained separately on the multi-centric **MAMA-MIA** public dataset (full training set and a high-resolution subset) using tumoral and peritumoral radiomic features, and evaluated on unseen internal and external cohorts:

| Split / Dataset            | Description                           | Segmentations |
| -------------------------- | ------------------------------------- | ------------- |
| Training (full)            | Multi-centric MAMA-MIA public dataset | 620           |
| Training (high-res subset) | High-resolution subset of MAMA-MIA    | 251           |
| Internal test (hold-out)   | Unseen MAMA-MIA test set              | 308           |
| External test              | Private external dataset (KI)         | 138           |

- 🏆 **Best-performing model:** **K-Nearest Neighbors (KNN)** classifier trained on the full training set (620 segmentations) using **tumoral** features. Incorporating peritumoral features did not yield statistically significant improvements.
- 📈 **Internal test performance (MAMA-MIA hold-out set):**
  - First post-contrast images: **AUC = 0.850** (95% CI: 0.806–0.894)
  - Subtraction images: **AUC = 0.825** (95% CI: 0.776–0.874)
- 🌍 **External generalization:** Demonstrated a **6.10% reduction** on the external private test set, confirming generalizability.
- 🛡️ **Trustworthy AI assessment:** Rigorously evaluated for **fairness**, **robustness**, and **explainability**.

## 📁 Repository Structure

Ensure the directory structure is organized as follows:

```text
├── config/
│   └── seg_quality/
│       ├── model/                  # Trained model, selected features, and threshold probability
│       ├── pyradiomics_config.yaml # PyRadiomics configuration file
│       └── seg_quality_config.yaml # Configuration file for the model
├── samples/                        # Sample images, segmentations, and expected outputs
│   ├── images/
│   ├── segmentations/
│   └── temp_dir/
├── src/
│   └── seg_quality/
│       ├── extract_radiomics.py    # Functions for radiomics extraction
│       └── pipeline.py             # Main pipeline of the segmentation quality model
├── main.py                         # Entry point to run the pipeline
├── README.md                       # This README file
├── requirements.txt                # Required Python packages
└── seg_quality_params.yaml         # Input parameters (image and segmentation paths)
```

## 🔄 Inputs and Outputs

### 📥 Inputs

1. **Image file:** Path to the breast MRI image in compressed NIfTI format (in which the segmentation was performed).
2. **Segmentation file:** Path to the corresponding tumor segmentation mask in compressed NIfTI format.
3. **Temporary/output directory:** Path to the directory (`temp_dir` in `config/seg_quality/seg_quality_config.yaml`) where temporary and output files generated during processing are stored.

The trained model and the corresponding selected features (along with the threshold probability) are stored in a separate folder inside `config/seg_quality/model/`.

### 📤 Outputs

The main outputs of the model are:

1. **Quality prediction:** Binary classification of segmentation quality (high vs. low).
2. **Probability score:** Probability that the sample belongs to the high-quality class.

The following files are written to the `temp_dir` directory:

- A **CSV file** containing the derived radiomic features.
- A **JSON file** containing the results (the probability score and the binary segmentation quality prediction).

## ⚙️ Requirements

- **Python:** `3.11.8`
- **Dependencies:** Listed in `requirements.txt`

## 🛠️ Installation

1. Clone this repository and move into the project directory:

   ```bash
   git clone https://github.com/adovrou/RadSQC-BreastTumors-MRI.git
   ```

2. Ensure Python `3.11.8` is installed in your environment.

3. Install the required Python libraries:

   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

1. Edit `seg_quality_params.yaml` to specify the paths to the input image and its corresponding tumor segmentation mask whose quality is to be evaluated.
2. Verify that `temp_dir` in `config/seg_quality/seg_quality_config.yaml` points to your desired directory for intermediate and output files.
3. Run the pipeline from the repository root:

   ```bash
   python main.py
   ```

## 📝 Citation

If you use this code in your research or find our paper useful, please cite the associated article:

**APA**

> Dovrou, A., Garrucho, L., Tsirikoglou, A., Ntoula, D., Ohashi, A., Karantanas, A. H., Agelaki, S., Tsiknakis, M., Diaz, O., Fotiadis, D. I., Strand, F., Igual, L., Lekadir, K., & Marias, K. (2026). Radiomics-Based Model for Segmentation Quality Control of Breast Tumors Reflecting Expert Perception: A Multi-Centric DCE-MRI Study. _Cancers_, _18_(24), 4100. https://doi.org/10.3390/cancers18244100

**BibTeX**

```bibtex
@article{dovrou2026radiomics,
  author  = {Dovrou, Aikaterini and Garrucho, Lidia and Tsirikoglou, Apostolia and Ntoula, Dimitra and Ohashi, Akane and Karantanas, Apostolos H. and Agelaki, Sofia and Tsiknakis, Manolis and Diaz, Oliver and Fotiadis, Dimitrios I. and Strand, F. and Igual, L. and Lekadir, K. and Marias, K.},
  title   = {Radiomics-Based Model for Segmentation Quality Control of Breast Tumors Reflecting Expert Perception: A Multi-Centric DCE-MRI Study},
  journal = {Cancers},
  year    = {2026},
  volume  = {18},
  number  = {24},
  pages   = {4100},
  url     = {[https://www.mdpi.com/2072-6694/18/24/4100](https://www.mdpi.com/2072-6694/18/24/4100)},
  doi     = {10.3390/cancers18244100}
}
```

## ⚖️ License

This project is licensed under the **Apache License, Version 2.0**. See the [LICENSE](LICENSE) file in this repository or visit [https://www.apache.org/licenses/LICENSE-2.0](https://www.apache.org/licenses/LICENSE-2.0) for the full text.

Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

## 🙏 Acknowledgements

This research has received funding from the European Union’s Horizon 2020 research and innovation programmes under grant agreement No. 101057699 (RadioVal Project).

## 📬 Contact

For questions or feedback, please contact:

- **Aikaterini Dovrou** — [dovrou@ics.forth.gr](mailto:dovrou@ics.forth.gr)
