# Phishing Website Detection by Machine Learning Techniques

> **Provenance / credit:** This project is based on the original open project by [shreyagopal](https://github.com/shreyagopal/Phishing-Website-Detection-by-Machine-Learning-Techniques). I, Ali Usman Tajik, adapted and re-ran it for learning: studying the feature-extraction approach, training/comparing the models below, and recording the results. Credit for the original project design goes to its author; this repository is my adaptation, not a claim of original authorship.


## Objective
A phishing website is a common social engineering method that mimics trustful uniform resource locators (URLs) and webpages. The objective of this project is to train machine learning models and deep neural nets on the dataset created to predict phishing websites. Both phishing and benign URLs of websites are gathered to form a dataset and from them required URL and website content-based features are extracted. The performance level of each model is measures and compared.

## Data Collection
The set of phishing URLs are collected from opensource service called **PhishTank**. This service provide a set of phishing URLs in multiple formats like csv, json etc. that gets updated hourly. To download the data: https://www.phishtank.com/developer_info.php. From this dataset, 5000 random phishing URLs are collected to train the ML models.

The legitimate URLs are obatined from the open datasets of the University of New Brunswick, https://www.unb.ca/cic/datasets/url-2016.html. This dataset has a collection of benign, spam, phishing, malware & defacement URLs. Out of all these types, the benign url dataset is considered for this project. From this dataset, 5000 random legitimate URLs are collected to train the ML models.

## Feature Extraction
The below mentioned category of features are extracted from the URL data:

1.   Address Bar based Features <br>
          &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;In this category 9 features are extracted.
2.   Domain based Features<br>
          &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;In this category 4 features are extracted.
3.   HTML & Javascript based Features<br>
          &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;In this category 4 features are extracted.

*The details pertaining to these features are mentioned in the [URL Feature Extraction.ipynb.](URL%20Feature%20Extraction.ipynb)[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AliTajikPrjacc/Phishing-Website-Detection-by-Machine-Learning-Techniques/blob/main/URL%20Feature%20Extraction.ipynb)*

So, all together 17 features are extracted from the 10,000 URL dataset and are stored in '[5.urldata.csv](DataFiles/5.urldata.csv)' file in the DataFiles folder.<br>
The features are referenced from the https://archive.ics.uci.edu/ml/datasets/Phishing+Websites.

## Models & Training

Before stating the ML model training, the data is split into 80-20 i.e., 8000 training samples & 2000 testing samples. From the dataset, it is clear that this is a supervised machine learning task. There are two major types of supervised machine learning problems, called classification and regression.

This data set comes under classification problem, as the input URL is classified as phishing (1) or legitimate (0). The supervised machine learning models (classification) considered to train the dataset in this project are:

* Decision Tree
* Random Forest
* Multilayer Perceptrons
* XGBoost
* Autoencoder Neural Network
* Support Vector Machines



## End Results
Accomplished **86.4% classification accuracy**, as measured by held-out test performance (80/20 split), by extracting 17 URL/HTML features and comparing six models — XGBoost performed best. So the model is saved to the file `XGBoostClassifier.pickle.dat`
### Next Steps
Possible extensions include a browser extension or a small GUI/API that takes a URL and predicts whether it is legitimate or phishing.


## Tech stack
Python · scikit-learn · XGBoost · pandas · Jupyter

## Project structure
```
Phishing-Website-Detection-by-Machine-Learning-Techniques/
├── URL Feature Extraction.ipynb                     # 17-feature extraction
├── Phishing Website Detection_Models & Training.ipynb
├── URLFeatureExtraction.py
├── requirements.txt
├── tests/test_url_feature_extraction.py  # offline unit tests
├── DataFiles/                                       # extracted feature CSVs
└── XGBoostClassifier.pickle.dat                     # best model (86.4%)
```

## How to run
```bash
git clone https://github.com/AliTajikPrjacc/Phishing-Website-Detection-by-Machine-Learning-Techniques.git
cd Phishing-Website-Detection-by-Machine-Learning-Techniques
pip install -r requirements.txt
python -m unittest discover -s tests -v   # offline feature tests, no network needed
jupyter notebook
```
Run the feature-extraction notebook first, then the models/training notebook (80/20 train-test split: 8,000 train / 2,000 test).

---

**Author:** Ali Usman Tajik — software engineer (full-stack, AI/ML, DevSecOps), Mardan, Pakistan.  
**Contact:** aliktajik@gmail.com · [LinkedIn](https://www.linkedin.com/in/ali-tajik-b6a3ba3aa) · [GitHub](https://github.com/AliTajikPrjacc)
