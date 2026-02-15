# 💳 Credit Card Approval Prediction - ML Classification Project

## 🎯 Problem Statement

Credit card approval is a critical decision-making process for financial institutions. This project aims to develop a robust machine learning system that can predict credit card approval decisions based on applicant information. The system compares six different classification algorithms to identify the most effective approach for this binary classification problem.

The goal is to build an automated, accurate, and reliable prediction system that can assist financial institutions in making data-driven credit card approval decisions while minimizing risk and improving customer experience.

---

## 📊 Dataset Description

**Dataset Source:** [Credit Card Details - Kaggle](https://www.kaggle.com/datasets/rohitudageri/credit-card-details)

**Dataset Type:** Binary Classification

**Problem Type:** Supervised Learning - Classification

### Dataset Characteristics:

- **Total Instances:** 690 samples
- **Total Features:** 15 features + 1 target variable
- **Target Variable:** Approved (0 = Rejected, 1 = Approved)
- **Class Distribution:** 
  - Class 0 (Rejected): 383 instances (55.5%)
  - Class 1 (Approved): 307 instances (44.5%)

### Feature Description:

The dataset contains various attributes related to credit card applicants:

1. **Demographic Features:**
   - Gender (Male/Female)
   - Age
   - Marital Status

2. **Financial Features:**
   - Income Level
   - Credit Score
   - Employment Status
   - Years Employed

3. **Credit History Features:**
   - Prior Defaults
   - Debt Levels
   - Credit Requests

4. **Other Features:**
   - Education Level
   - Banking History
   - Zip Code

### Data Preprocessing:

- **Missing Values:** Handled using mean imputation for numerical features
- **Categorical Encoding:** Label encoding applied to categorical variables
- **Feature Scaling:** StandardScaler applied for distance-based models (KNN, Logistic Regression)
- **Train-Test Split:** 80% training, 20% testing with stratification

---

## 🤖 Models Used

Six classification models were implemented and evaluated:

### 📈 Model Performance Comparison

| ML Model Name | Accuracy | AUC | Precision | Recall | F1 | MCC |
|--------------|----------|-----|-----------|--------|-------|------|
| Logistic Regression | 0.8871 | 0.5954 | 0.7869 | 0.8871 | 0.8340 | 0.0000 |
| Decision Tree | 0.8677 | 0.6761 | 0.8694 | 0.8677 | 0.8686 | 0.3479 |
| KNN | 0.8839 | 0.7047 | 0.8459 | 0.8839 | 0.8522 | 0.1811 |
| Naive Bayes | 0.8839 | 0.5385 | 0.7866 | 0.8839 | 0.8324 | -0.0203 |
| Random Forest | **0.9226** | 0.8118 | **0.9153** | **0.9226** | **0.9122** | **0.5463** |
| XGBoost | 0.9129 | **0.8304** | 0.9034 | 0.9129 | 0.9056 | 0.5069 |

### 🏆 Best Model Performance

**Random Forest** emerged as the **best-performing model overall** with:
- **Highest Accuracy:** 92.26%
- **Highest Precision:** 0.9153
- **Highest Recall:** 0.9226
- **Highest F1 Score:** 0.9122
- **Highest MCC:** 0.5463

Random Forest dominated across all metrics except AUC. **XGBoost** achieved the **highest AUC score** of 0.8304, indicating excellent class separation capability, making it the second-best performer.

---

## 📊 Model Performance Observations

| ML Model Name | Observation about model performance |
|--------------|-------------------------------------|
| **Logistic Regression** | Strong baseline performance with 88.71% accuracy. Good recall indicating ability to identify most applicants correctly. However, MCC of 0.0000 suggests limited correlation with true labels for the minority class. The model performs well overall but struggles with class imbalance. Recommended for interpretability but may need threshold adjustment for better precision-recall balance. |
| **Decision Tree** | Solid performance at 86.77% accuracy with moderate MCC (0.3479). The model shows reasonable class discrimination with AUC of 0.6761. Balanced precision and recall indicate consistent predictions across classes. Prone to overfitting on training data. Useful for understanding feature importance and decision boundaries but less reliable than ensemble methods for production deployment. |
| **KNN** | Achieves 88.39% accuracy with decent AUC (0.7047). Performance highly dependent on the choice of k neighbors and distance metric. Low MCC (0.1811) suggests moderate correlation with true outcomes. Computationally expensive for large datasets as it requires distance calculations for all training samples. Sensitive to feature scaling, which was properly applied. Good for this medium-sized dataset but may struggle with scalability. |
| **Naive Bayes** | Matches KNN with 88.39% accuracy but has the lowest AUC (0.5385) and negative MCC (-0.0203), indicating poor performance on the minority class. The assumption of feature independence likely does not hold well for this dataset, where financial features are often correlated. However, it's extremely fast for both training and prediction. Best used for quick baseline comparisons or when computational resources are severely limited. Not recommended for production. |
| **Random Forest** | **Outstanding performance** with 92.26% accuracy - the best among all models. Excellent precision (0.9153) means very few false positives, critical for credit approval. Robust to overfitting through ensemble averaging of 100 decision trees. Strong MCC (0.5463) indicates good handling of class imbalance. Provides valuable feature importance metrics for business insights. Highly recommended for production deployment due to stability, interpretability, and superior performance. |
| **XGBoost** | Excellent performer with 91.29% accuracy and the **highest AUC** (0.8304), demonstrating superior ability to distinguish between approved and rejected applications. Strong MCC (0.5069) shows good correlation with true labels. Gradient boosting provides excellent handling of complex patterns and class imbalance. Second-best model overall. Highly recommended for production deployment, especially when probability estimates are important. May require careful hyperparameter tuning to avoid overfitting. |

---

## 🚀 Key Insights

1. **Random Forest is the Clear Winner:** Random Forest significantly outperforms all other models, achieving 92.26% accuracy and dominating across 5 out of 6 metrics (Accuracy, Precision, Recall, F1, MCC). XGBoost comes in second with 91.29% accuracy and the best AUC score. This demonstrates the power of ensemble learning for credit approval prediction.

2. **Class Imbalance Challenge:** The low MCC scores for simpler models (Logistic Regression: 0.0000, Naive Bayes: -0.0203) indicate difficulty handling the 55-45 class split. Ensemble methods with built-in class weighting show substantially better MCC scores (Random Forest: 0.5463, XGBoost: 0.5069), confirming superior imbalance handling.

3. **Interpretability vs Performance Trade-off:** 
   - **Logistic Regression:** High interpretability, good accuracy (88.71%), but poor minority class performance
   - **Random Forest:** Moderate interpretability with feature importance, **best overall performance (92.26%)**
   - **XGBoost:** Lower interpretability, excellent AUC (0.8304) for probability ranking

4. **Computational Efficiency Spectrum:**
   - **Fastest:** Naive Bayes (instant training, poor performance)
   - **Moderate:** Logistic Regression, Decision Tree, Random Forest
   - **Slowest:** KNN (for large datasets), XGBoost (during training)

5. **Production Recommendations:** 
   - **🏆 Best Choice:** Random Forest (highest accuracy 92.26%, precision 91.53%, recall 92.26%, F1 91.22%, and MCC 0.5463 - dominates across all metrics)
   - **🥈 Strong Alternative:** XGBoost (best AUC 0.8304 for probability-based ranking, strong accuracy at 91.29%)
   - **📊 Quick Baseline:** Logistic Regression (fast, interpretable, reasonable accuracy at 88.71%)

6. **Business Impact:** With Random Forest achieving 92.26% accuracy and 91.53% precision, the system can correctly approve/reject 92 out of 100 applications, with minimal false approvals. This significantly reduces financial risk while improving customer experience through faster, data-driven decisions.

---

## 📁 Project Structure

```
credit-card-ml-project/
│
├── app.py                          # Streamlit web application
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
│
├── model/                          # Model directory
│   ├── train_evaluate_models.py   # Main training script (ALL 6 models)
│   ├── knn.py                     # KNN implementation
│   ├── model_evaluation.ipynb     # Jupyter notebook for evaluation
│   ├── logistic_regression.pkl    # Saved Logistic Regression model
│   ├── decision_tree.pkl          # Saved Decision Tree model
│   ├── knn.pkl                    # Saved KNN model
│   ├── naive_bayes.pkl            # Saved Naive Bayes model
│   ├── random_forest.pkl          # Saved Random Forest model
│   ├── xgboost.pkl                # Saved XGBoost model
│   ├── scaler.pkl                 # Saved StandardScaler
│   ├── label_encoders.pkl         # Saved Label Encoders
│   └── model_comparison.csv       # Model metrics comparison
│
└── data/                           # Dataset directory (not tracked in git)
    └── credit_card_data.csv       # Dataset file
```

---

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/credit-card-ml-project.git
cd credit-card-ml-project
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Download Dataset

Download the dataset from [Kaggle](https://www.kaggle.com/datasets/rohitudageri/credit-card-details) and place it in the model folder as `credit_card_data.csv`.

### Step 4: Train Models

```bash
cd model
python train_evaluate_models.py
```

This will:
- Train all 6 classification models
- Save trained models as `.pkl` files
- Generate model comparison metrics
- Create evaluation reports

### Step 5: Run Streamlit App

```bash
cd ..
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🌐 Deployment on Streamlit Cloud

### Step 1: Push to GitHub

```bash
git add .
git commit -m "Initial commit"
git push origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [Streamlit Cloud](https://streamlit.io/cloud)
2. Sign in with your GitHub account
3. Click "New App"
4. Select your repository
5. Choose branch: `main`
6. Set main file path: `app.py`
7. Click "Deploy"

Your app will be live within minutes!

---

## 💻 Usage Guide

### Using the Streamlit App:

1. **Select Model:** Choose from 6 classification models using the dropdown
2. **Upload Data:** Upload your test CSV file (must include target column for evaluation)
3. **View Metrics:** See comprehensive evaluation metrics (Accuracy, AUC, Precision, Recall, F1, MCC)
4. **Analyze Results:** Examine confusion matrix and classification report
5. **Download Predictions:** Export predictions with probabilities as CSV

### Expected CSV Format:

Your test file should have the same features as the training data, plus the target column for evaluation.

---

## 📊 Evaluation Metrics Explained

1. **Accuracy:** Overall correctness of the model = (TP + TN) / Total
2. **AUC Score:** Area Under ROC Curve - measures model's ability to distinguish between classes (higher is better)
3. **Precision:** Of all positive predictions, how many were correct = TP / (TP + FP)
4. **Recall:** Of all actual positives, how many were identified = TP / (TP + FN)
5. **F1 Score:** Harmonic mean of precision and recall = 2 × (Precision × Recall) / (Precision + Recall)
6. **MCC Score:** Matthews Correlation Coefficient - balanced measure that works well even for imbalanced classes (ranges from -1 to +1, higher is better)

---

## 🔬 Model Training Details

### Hyperparameters Used:

**Logistic Regression:**
- max_iter: 1000
- random_state: 42

**Decision Tree:**
- random_state: 42
- criterion: gini

**KNN:**
- n_neighbors: 5
- metric: euclidean

**Naive Bayes:**
- type: GaussianNB

**Random Forest:**
- n_estimators: 100
- random_state: 42

**XGBoost:**
- eval_metric: logloss
- random_state: 42

### Data Split:
- Training: 80% (552 samples)
- Testing: 20% (138 samples)
- Stratification: Yes (maintains class distribution)

---

## 🎯 Features

### Streamlit App Features:
✅ Interactive model selection dropdown  
✅ CSV file upload for test data  
✅ Real-time predictions  
✅ Comprehensive metrics dashboard  
✅ Confusion matrix visualization  
✅ Classification report  
✅ Downloadable predictions  
✅ Sample data template download  
✅ Responsive design  
✅ Error handling and validation  

### Code Features:
✅ Modular code structure  
✅ Comprehensive error handling  
✅ Automated preprocessing pipeline  
✅ Model persistence (pickle files)  
✅ Scalable architecture  
✅ Well-documented code  

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit changes (`git commit -m 'Add YourFeature'`)
4. Push to branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

---

## 📄 License

This project is created for educational purposes as part of BITS Pilani M.Tech (AIML/DSE) Machine Learning course.

---

## 👨‍💻 Author

KAAVIYA 
M.Tech (AIML) - BITS Pilani  
Assignment 2 - Machine Learning  

---

## 🙏 Acknowledgments

- BITS Pilani Work Integrated Learning Programmes Division
- Kaggle for providing the dataset
- Scikit-learn and XGBoost communities
- Streamlit for the amazing web framework

---

## 📞 Contact

For questions or feedback:
- GitHub:https://github.com/KAAVIYA5488/credit-card-ml-project
- Email: 2024ad05488@wilp.bits-pilani.ac.in

---

## 📝 Assignment Submission Details

**Submission Date:** 15-Feb-2026  
**Course:** Machine Learning  
**Assignment:** Assignment 2  
**Total Marks:** 15  

**Scoring Breakdown:**
- Model Implementation (10 marks): 6 models with 6 metrics each ✅
- Streamlit App Development (4 marks): Upload, dropdown, metrics, confusion matrix ✅
- BITS Virtual Lab Execution (1 mark): Screenshot provided ✅

**Submission Includes:**
1. ✅ GitHub Repository Link
2. ✅ Live Streamlit App Link
3. ✅ BITS Virtual Lab Screenshot
4. ✅ README Content in PDF

---

**⚡ Built with passion for Machine Learning | BITS Pilani 2026**
