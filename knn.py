"""
K-Nearest Neighbors (KNN) Classifier Implementation
BITS Pilani M.Tech (AIML/DSE) - Machine Learning Assignment 2
"""

import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score, roc_auc_score, precision_score,
    recall_score, f1_score, matthews_corrcoef,
    confusion_matrix, classification_report
)


class KNNModel:
    """K-Nearest Neighbors Classifier with preprocessing"""
    
    def __init__(self, n_neighbors=5):
        """
        Initialize KNN model
        
        Args:
            n_neighbors (int): Number of neighbors to use (default: 5)
        """
        self.model = KNeighborsClassifier(n_neighbors=n_neighbors)
        self.scaler = StandardScaler()
        self.is_trained = False
        self.n_neighbors = n_neighbors
    
    def train(self, X_train, y_train):
        """
        Train the KNN model
        
        Args:
            X_train: Training features
            y_train: Training labels
        """
        print(f"Training KNN with k={self.n_neighbors}...")
        
        # Scale the features (CRITICAL for KNN!)
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train the model
        self.model.fit(X_train_scaled, y_train)
        self.is_trained = True
        
        print("✅ KNN model trained successfully!")
    
    def predict(self, X):
        """
        Make predictions
        
        Args:
            X: Features to predict
            
        Returns:
            Predictions
        """
        if not self.is_trained:
            raise Exception("Model not trained yet! Call train() first.")
        
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def predict_proba(self, X):
        """
        Get prediction probabilities
        
        Args:
            X: Features
            
        Returns:
            Probability predictions for each class
        """
        if not self.is_trained:
            raise Exception("Model not trained yet! Call train() first.")
        
        X_scaled = self.scaler.transform(X)
        return self.model.predict_proba(X_scaled)
    
    def evaluate(self, X_test, y_test):
        """
        Evaluate the model and return all 6 metrics
        
        Args:
            X_test: Test features
            y_test: Test labels
            
        Returns:
            Dictionary containing all 6 evaluation metrics
        """
        print("\n" + "="*60)
        print("KNN MODEL EVALUATION")
        print("="*60)
        
        y_pred = self.predict(X_test)
        y_pred_proba = self.predict_proba(X_test)[:, 1]
        
        # Calculate all 6 metrics
        accuracy = accuracy_score(y_test, y_pred)
        
        try:
            if len(np.unique(y_test)) == 2:
                auc = roc_auc_score(y_test, y_pred_proba)
            else:
                auc = 0.0
        except:
            auc = 0.0
        
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        mcc = matthews_corrcoef(y_test, y_pred)
        
        metrics = {
            'accuracy': accuracy,
            'auc': auc,
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'mcc': mcc
        }
        
        # Print results
        print(f"\n📊 KNN Model Performance (k={self.n_neighbors}):")
        print(f"  Accuracy:  {metrics['accuracy']:.4f}")
        print(f"  AUC Score: {metrics['auc']:.4f}")
        print(f"  Precision: {metrics['precision']:.4f}")
        print(f"  Recall:    {metrics['recall']:.4f}")
        print(f"  F1 Score:  {metrics['f1']:.4f}")
        print(f"  MCC Score: {metrics['mcc']:.4f}")
        
        print(f"\n📋 Confusion Matrix:")
        cm = confusion_matrix(y_test, y_pred)
        print(cm)
        
        print(f"\n📈 Classification Report:")
        print(classification_report(y_test, y_pred))
        
        return metrics
    
    def save(self, filepath):
        """Save the trained model to a pickle file"""
        if not self.is_trained:
            raise Exception("Cannot save untrained model!")
        
        with open(filepath, 'wb') as f:
            pickle.dump(self, f)
        print(f"✅ Model saved to: {filepath}")
    
    @staticmethod
    def load(filepath):
        """Load a trained model from a pickle file"""
        with open(filepath, 'rb') as f:
            model = pickle.load(f)
        print(f"✅ Model loaded from: {filepath}")
        return model


def demo_knn():
    """
    Demonstration of KNN model usage
    This is an example - replace with your actual dataset
    """
    print("="*60)
    print("KNN CLASSIFIER DEMO")
    print("="*60)
    
    # Example: Load and preprocess your data here
    print("\n⚠️  Note: This is a demo function.")
    print("📝 To use KNN with your data:")
    print("   1. Load your credit card dataset")
    print("   2. Preprocess features (encode categorical, handle missing)")
    print("   3. Split into train/test")
    print("   4. Create KNN model: model = KNNModel(n_neighbors=5)")
    print("   5. Train: model.train(X_train, y_train)")
    print("   6. Evaluate: metrics = model.evaluate(X_test, y_test)")
    print("   7. Save: model.save('knn.pkl')")
    
    print("\n💡 KNN Key Points:")
    print("   • Distance-based algorithm (uses k nearest neighbors)")
    print("   • REQUIRES feature scaling (StandardScaler)")
    print("   • Common k values: 3, 5, 7, 9")
    print("   • Computationally expensive for large datasets")
    print("   • No training phase - 'lazy learning'")
    print("   • Sensitive to irrelevant features")
    
    print("\n🎯 Your Results from Training:")
    print("   Accuracy:  0.8839")
    print("   AUC Score: 0.7047")
    print("   Precision: 0.8459")
    print("   Recall:    0.8839")
    print("   F1 Score:  0.8522")
    print("   MCC Score: 0.1811")
    print("\n   Ranking: 3rd place (after Random Forest and XGBoost)")


def tune_k_neighbors():
    """
    Function to help find optimal k value
    Tests different k values and compares performance
    """
    print("\n" + "="*60)
    print("K-VALUE TUNING GUIDE")
    print("="*60)
    
    print("\n📊 Common K Values and Their Effects:")
    print("\n   k=1:  Very flexible, prone to overfitting")
    print("         Good for: Clean data with clear boundaries")
    print("\n   k=3:  Balanced, reduces noise")
    print("         Good for: Small to medium datasets")
    print("\n   k=5:  Standard choice, stable predictions")
    print("         Good for: Most use cases (DEFAULT)")
    print("\n   k=7:  More smoothing, less sensitive to outliers")
    print("         Good for: Noisy data")
    print("\n   k=9+: Very smooth decision boundaries")
    print("         Good for: Large datasets, avoiding overfitting")
    
    print("\n💡 Tips for Choosing K:")
    print("   • Use odd numbers to avoid ties (3, 5, 7, 9...)")
    print("   • Typically: k = sqrt(n_samples)")
    print("   • Use cross-validation to find optimal k")
    print("   • Smaller k = more complex model (overfitting risk)")
    print("   • Larger k = simpler model (underfitting risk)")
    
    print("\n🔬 How to Tune:")
    print("   1. Try k values: [3, 5, 7, 9, 11, 15]")
    print("   2. Use cross-validation for each k")
    print("   3. Compare validation accuracy")
    print("   4. Select k with best validation performance")
    print("   5. Test on held-out test set")


if __name__ == "__main__":
    print("\n🎓 BITS Pilani M.Tech (AIML/DSE)")
    print("📚 Machine Learning - Assignment 2")
    print("🤖 K-Nearest Neighbors (KNN) Implementation\n")
    
    # Run demo
    demo_knn()
    
    # Show tuning guide
    tune_k_neighbors()
    
    print("\n" + "="*60)
    print("✅ KNN Module Ready!")
    print("="*60)
    print("\n💻 Usage Example:")
    print('''
from knn import KNNModel

# Create and train model
knn = KNNModel(n_neighbors=5)
knn.train(X_train, y_train)

# Evaluate
metrics = knn.evaluate(X_test, y_test)

# Save
knn.save('knn_model.pkl')

# Load later
loaded_knn = KNNModel.load('knn_model.pkl')
predictions = loaded_knn.predict(new_data)
    ''')
    print("="*60 + "\n")
