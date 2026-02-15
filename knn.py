"""
K-Nearest Neighbors (KNN) Classifier Implementation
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
            n_neighbors (int): Number of neighbors to use
        """
        self.model = KNeighborsClassifier(n_neighbors=n_neighbors)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X_train, y_train):
        """
        Train the KNN model
        
        Args:
            X_train: Training features
            y_train: Training labels
        """
        # Scale the features (important for KNN)
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train the model
        self.model.fit(X_train_scaled, y_train)
        self.is_trained = True
        
        print("KNN model trained successfully!")
    
    def predict(self, X):
        """
        Make predictions
        
        Args:
            X: Features to predict
            
        Returns:
            Predictions
        """
        if not self.is_trained:
            raise Exception("Model not trained yet!")
        
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def predict_proba(self, X):
        """
        Get prediction probabilities
        
        Args:
            X: Features
            
        Returns:
            Probability predictions
        """
        if not self.is_trained:
            raise Exception("Model not trained yet!")
        
        X_scaled = self.scaler.transform(X)
        return self.model.predict_proba(X_scaled)
    
    def evaluate(self, X_test, y_test):
        """
        Evaluate the model and return all 6 metrics
        
        Args:
            X_test: Test features
            y_test: Test labels
            
        Returns:
            Dictionary of metrics
        """
        y_pred = self.predict(X_test)
        y_pred_proba = self.predict_proba(X_test)[:, 1]
        
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'auc': roc_auc_score(y_test, y_pred_proba) if len(np.unique(y_test)) == 2 else 0.0,
            'precision': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1': f1_score(y_test, y_pred, average='weighted', zero_division=0),
            'mcc': matthews_corrcoef(y_test, y_pred)
        }
        
        print("\nKNN Model Evaluation Metrics:")
        print(f"  Accuracy:  {metrics['accuracy']:.4f}")
        print(f"  AUC Score: {metrics['auc']:.4f}")
        print(f"  Precision: {metrics['precision']:.4f}")
        print(f"  Recall:    {metrics['recall']:.4f}")
        print(f"  F1 Score:  {metrics['f1']:.4f}")
        print(f"  MCC Score: {metrics['mcc']:.4f}")
        
        print(f"\nConfusion Matrix:\n{confusion_matrix(y_test, y_pred)}")
        print(f"\nClassification Report:\n{classification_report(y_test, y_pred)}")
        
        return metrics
    
    def save(self, filepath):
        """Save the trained model to a pickle file"""
        with open(filepath, 'wb') as f:
            pickle.dump(self, f)
        print(f"Model saved to {filepath}")
    
    @staticmethod
    def load(filepath):
        """Load a trained model from a pickle file"""
        with open(filepath, 'rb') as f:
            model = pickle.load(f)
        print(f"Model loaded from {filepath}")
        return model


def main():
    """Example usage of KNN model"""
    print("KNN Classifier - Training Script")
    print("=" * 50)
    
    # Note: Replace with actual data loading
    # This is a placeholder example
    print("\nNote: Update the data loading section with actual dataset path")
    print("Current implementation expects preprocessed data")
    

if __name__ == "__main__":
    main()
