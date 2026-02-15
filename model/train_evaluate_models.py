"""
Credit Card Approval Prediction - Model Training and Evaluation
This script trains 6 classification models and evaluates them with 6 metrics
"""

import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (
    accuracy_score, roc_auc_score, precision_score, 
    recall_score, f1_score, matthews_corrcoef,
    confusion_matrix, classification_report
)
import warnings
warnings.filterwarnings('ignore')


def load_and_preprocess_data(filepath):
    """Load and preprocess the credit card dataset"""
    print("Loading dataset...")
    df = pd.read_csv(filepath)
    
    print(f"Dataset shape: {df.shape}")
    print(f"\nColumn names: {df.columns.tolist()}")
    print(f"\nFirst few rows:\n{df.head()}")
    print(f"\nDataset info:\n{df.info()}")
    print(f"\nMissing values:\n{df.isnull().sum()}")
    
    # Identify target column (typically named 'Approved', 'label', 'target', etc.)
    # Adjust this based on actual dataset
    possible_targets = ['Approved', 'Label', 'label', 'target', 'Target', 'Class', 'class']
    target_col = None
    
    for col in possible_targets:
        if col in df.columns:
            target_col = col
            break
    
    if target_col is None:
        # If no standard name found, assume last column is target
        target_col = df.columns[-1]
        print(f"\nAssuming '{target_col}' is the target column")
    else:
        print(f"\nTarget column identified: {target_col}")
    
    # Separate features and target
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    # Handle categorical variables
    categorical_cols = X.select_dtypes(include=['object']).columns
    print(f"\nCategorical columns: {categorical_cols.tolist()}")
    
    # Label encoding for categorical variables
    label_encoders = {}
    for col in categorical_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
        label_encoders[col] = le
    
    # Ensure target is binary (0 and 1)
    if y.dtype == 'object':
        le_target = LabelEncoder()
        y = le_target.fit_transform(y)
        print(f"\nTarget classes: {le_target.classes_}")
    
    # Handle missing values
    X = X.fillna(X.mean())
    
    print(f"\nClass distribution:\n{pd.Series(y).value_counts()}")
    
    return X, y, label_encoders


def evaluate_model(model, X_train, X_test, y_train, y_test, model_name):
    """Train model and calculate all 6 evaluation metrics"""
    print(f"\n{'='*60}")
    print(f"Training {model_name}...")
    print(f"{'='*60}")
    
    # Train the model
    model.fit(X_train, y_train)
    
    # Make predictions
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, 'predict_proba') else y_pred
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    
    # For AUC, handle multi-class if needed
    try:
        if len(np.unique(y_test)) == 2:
            auc = roc_auc_score(y_test, y_pred_proba)
        else:
            auc = roc_auc_score(y_test, model.predict_proba(X_test), multi_class='ovr')
    except:
        auc = 0.0
    
    precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
    recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
    f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
    mcc = matthews_corrcoef(y_test, y_pred)
    
    # Print results
    print(f"\nResults for {model_name}:")
    print(f"  Accuracy:  {accuracy:.4f}")
    print(f"  AUC Score: {auc:.4f}")
    print(f"  Precision: {precision:.4f}")
    print(f"  Recall:    {recall:.4f}")
    print(f"  F1 Score:  {f1:.4f}")
    print(f"  MCC Score: {mcc:.4f}")
    
    print(f"\nConfusion Matrix:\n{confusion_matrix(y_test, y_pred)}")
    print(f"\nClassification Report:\n{classification_report(y_test, y_pred)}")
    
    # Save model
    model_filename = f'{model_name.lower().replace(" ", "_")}.pkl'
    with open(model_filename, 'wb') as f:
        pickle.dump(model, f)
    print(f"\nModel saved as: {model_filename}")
    
    return {
        'Model': model_name,
        'Accuracy': accuracy,
        'AUC': auc,
        'Precision': precision,
        'Recall': recall,
        'F1': f1,
        'MCC': mcc
    }


def main():
    """Main function to train all 6 models"""
    
    # Load and preprocess data
    # Replace 'credit_card_data.csv' with your actual file path
    filepath = 'credit_card_data.csv'
    X, y, label_encoders = load_and_preprocess_data(filepath)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Save scaler
    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    
    # Save label encoders
    with open('label_encoders.pkl', 'wb') as f:
        pickle.dump(label_encoders, f)
    
    print(f"\nTraining set size: {X_train.shape}")
    print(f"Test set size: {X_test.shape}")
    
    # Define models
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'KNN': KNeighborsClassifier(n_neighbors=5),
        'Naive Bayes': GaussianNB(),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'XGBoost': XGBClassifier(eval_metric='logloss', random_state=42)
    }
    
    # Train and evaluate all models
    results = []
    for model_name, model in models.items():
        # Use scaled data for models that benefit from scaling
        if model_name in ['Logistic Regression', 'KNN', 'Naive Bayes']:
            result = evaluate_model(model, X_train_scaled, X_test_scaled, 
                                   y_train, y_test, model_name)
        else:
            result = evaluate_model(model, X_train, X_test, 
                                   y_train, y_test, model_name)
        results.append(result)
    
    # Create results DataFrame
    results_df = pd.DataFrame(results)
    results_df = results_df.round(4)
    
    # Save results
    results_df.to_csv('model_comparison.csv', index=False)
    
    # Print final comparison
    print("\n" + "="*80)
    print("FINAL MODEL COMPARISON")
    print("="*80)
    print(results_df.to_string(index=False))
    print("\n")
    
    # Identify best model for each metric
    print("Best Models by Metric:")
    for metric in ['Accuracy', 'AUC', 'Precision', 'Recall', 'F1', 'MCC']:
        best_idx = results_df[metric].idxmax()
        print(f"  {metric:12s}: {results_df.loc[best_idx, 'Model']:20s} ({results_df.loc[best_idx, metric]:.4f})")
    
    print("\nAll models trained and saved successfully!")


if __name__ == "__main__":
    main()
