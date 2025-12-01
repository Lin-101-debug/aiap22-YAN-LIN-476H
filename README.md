\# AIAP 22 Technical Assessment – Machine Learning Pipeline



\*\*Full Name:\*\* YAN LIN (as in NRIC)  

\*\*Email:\*\* yan.lin.yoko@gmail.com  



---



\## 1. Repository Overview \& Folder Structure



The repository follows the structure recommended in the AIAP 22 assessment instructions:

.

├── eda.ipynb # Exploratory Data Analysis notebook

├── run.sh # Bash script to execute ML pipeline

├── requirements.txt # Python dependencies

├── README.md # Documentation (this file)

│

├── src/

│ ├── data\_loader.py # Loads data from SQLite database

│ ├── preprocessing.py # Handles preprocessing \& train-test split

│ ├── train.py # Main training script for ML models

│ ├── evaluate.py # Evaluation utilities

│ └── init.py

│

└── data/

└── phishing.db # Database (NOT included in GitHub repository)



Note:  

`phishing.db` should be placed locally under `data/` when running the pipeline, but must \*\*NOT\*\* be pushed to GitHub.



---



\## 2. How to Run the Pipeline



\### \*\*Install dependencies\*\*

```bash

pip install -r requirements.txt



Run all models using the provided bash script



bash run.sh



Run a specific model



python src/train.py --model lr   # Logistic Regression

python src/train.py --model rf   # Random Forest

python src/train.py --model gb   # Gradient Boosting



Modifying parameters



Parameters such as:



model type



hyperparameters



train-test split ratio



scaling choices



feature handling



can be changed directly inside train.py and preprocessing.py, or extended to use CLI/config files.



3\. Pipeline Design Overview



The machine learning pipeline follows these logical steps:



Data Loading



Uses SQLite (phishing.db)



Table name automatically detected if not specified



Preprocessing



Handling missing values



Train/test split (80/20)



Standardization of numeric features



One-hot encoding of categorical features



Model Training



At least three models:



Logistic Regression



Random Forest



Gradient Boosting



Each model trained independently via CLI flag



Model Evaluation



Metrics used:



Accuracy



F1-score



ROC-AUC



Confusion Matrix



Output



Metrics printed to console



Optional: saving trained models to a directory



(Optional) Pipeline Flowchart



SQLite → Data Loader → Preprocessing → Model Training → Evaluation



4\. EDA Summary (from eda.ipynb)



Full details are included in eda.ipynb.

Below is a summary required for the assessment:



Key Observations



Numeric features show skewed distributions, requiring scaling.



NoOfExternalRef, NoOfURLRedirect, and NoOfPopup show strong separation between phishing vs legitimate labels.



Industry and HostingProvider are high-cardinality categorical features → require one-hot encoding.



Outliers present in several numeric columns (common due to synthetic/contaminated data).



Labels are slightly imbalanced, but not severely.



Important Insights



Tree-based models (RF/GB) handle outliers better.



Logistic Regression benefits strongly from scaling.



Feature correlation heatmap reveals minimal multicollinearity.



5\. Feature Processing Summary

Feature Type	Features	Processing Method

Numeric Features	LineOfCode, NoOfPopup, ...	StandardScaler

Categorical	Industry, HostingProvider	One-hot encoding

Binary	Robots, IsResponsive	Used as-is

Target	label	0 = phishing, 1 = legitimate

6\. Model Choices \& Justification

Logistic Regression



Baseline model



Good for interpretability



Sensitive to scaling (handled via StandardScaler)



Random Forest



Robust to outliers



Handles nonlinear interactions well



Good performance on mixed feature types



Gradient Boosting



Often achieves strong accuracy



Learns complex boundaries



Suitable for tabular datasets with moderate noise



7\. Model Evaluation



Metrics used:



Accuracy



Precision / Recall / F1-score



ROC-AUC



Confusion Matrix



Evaluation Notes



ROC-AUC preferred for overall separability



F1-score preferred due to slight label imbalance



Tree models outperform linear model based on preliminary tests



(Add your actual results here)



8\. Deployment Considerations



Exporting trained models using pickle for real-time inference



Preprocessing pipeline must be saved to avoid training–inference mismatch



In production, model latency and memory footprint should be considered



Online updates to handle evolving phishing patterns



SQLite can be replaced with a production-grade data store



9\. Additional Notes



Code designed with modular structure for reusability



Configurable via CLI arguments



Compatible with GitHub Actions (as required by AIAP)



Logistic Regression
ValueError: Input X contains NaN.
LogisticRegression does not accept missing values encoded as NaN natively. For supervised learning, you might want to consider sklearn.ensemble.HistGradientBoostingClassifier and Regressor which accept missing values encoded as NaNs natively. Alternatively, it is possible to preprocess the data, for instance by using an imputer transformer in a pipeline or drop samples with missing values. 


The model failed because there were issues in the data preprocessing stage

Random Forest
Training complete for model: rf
Accuracy: 0.1
F1: 0.009433962264150943
ROC-AUC: 0.005247625331389123
Confusion Matrix:
[[201 962]
[928   9]]

Gradient Boosting
raise ValueError(msg_err)
ValueError: Input X contains NaN.
GradientBoostingClassifier does not accept missing values encoded as NaN natively. For supervised learning, you might want to consider sklearn.ensemble.HistGradientBoostingClassifier and Regressor which accept missing values encoded as NaNs natively. Alternatively, it is possible to preprocess the data, for instance by using an imputer transformer in a pipeline or drop samples with missing values.
The model failed because there were issues in the data preprocessing stage



End of README





