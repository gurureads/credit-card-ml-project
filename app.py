"""
Credit Card Approval Prediction - Streamlit Web Application
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import (
    accuracy_score, roc_auc_score, precision_score,
    recall_score, f1_score, matthews_corrcoef,
    confusion_matrix, classification_report
)
import plotly.figure_factory as ff
import plotly.express as px


# Page configuration
st.set_page_config(
    page_title="Credit Card Approval Predictor",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 42px;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 20px;
    }
    .sub-header {
        font-size: 24px;
        color: #2c3e50;
        margin-top: 20px;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)


# Title
st.markdown('<p class="main-header">💳 Credit Card Approval Prediction System</p>', unsafe_allow_html=True)
st.markdown("---")


# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/clouds/200/000000/bank-card-back-side.png", width=150)
    st.title("📊 ML Model Selection")
    
    # Model selection dropdown
    model_options = {
        'Logistic Regression': 'logistic_regression.pkl',
        'Decision Tree': 'decision_tree.pkl',
        'K-Nearest Neighbors (KNN)': 'knn.pkl',
        'Naive Bayes': 'naive_bayes.pkl',
        'Random Forest': 'random_forest.pkl',
        'XGBoost': 'xgboost.pkl'
    }
    
    selected_model_name = st.selectbox(
        "Choose a Classification Model:",
        list(model_options.keys()),
        help="Select the machine learning model for predictions"
    )
    
    st.markdown("---")
    st.info("""
    **How to use:**
    1. Select a model from dropdown
    2. Upload your test CSV file
    3. View predictions and metrics
    4. Analyze confusion matrix
    """)
    
    st.markdown("---")
    st.markdown("### 📚 About the Models")
    
    model_descriptions = {
        'Logistic Regression': 'Linear model for binary classification using sigmoid function',
        'Decision Tree': 'Tree-based model that splits data based on feature values',
        'K-Nearest Neighbors (KNN)': 'Instance-based learning using k nearest neighbors',
        'Naive Bayes': 'Probabilistic classifier based on Bayes theorem',
        'Random Forest': 'Ensemble of decision trees for robust predictions',
        'XGBoost': 'Gradient boosting algorithm for high performance'
    }
    
    with st.expander(f"ℹ️ About {selected_model_name}"):
        st.write(model_descriptions[selected_model_name])


# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<p class="sub-header">📤 Upload Test Data</p>', unsafe_allow_html=True)
    
    # File upload
    uploaded_file = st.file_uploader(
        "Upload your CSV file containing test data",
        type=['csv'],
        help="Upload a CSV file with the same features as training data"
    )
    
    # Sample data download option
    if st.button("📥 Download Sample Test Data Template"):
        # Create sample template
        sample_data = pd.DataFrame({
            'Feature1': [0, 1, 0],
            'Feature2': [1.5, 2.3, 1.8],
            'Feature3': [30, 45, 35],
            'Label': [0, 1, 0]  # Include target for evaluation
        })
        
        csv = sample_data.to_csv(index=False)
        st.download_button(
            label="Download CSV Template",
            data=csv,
            file_name="test_data_template.csv",
            mime="text/csv"
        )
        st.success("✅ Click the button above to download the template!")

with col2:
    st.markdown('<p class="sub-header">🎯 Selected Model</p>', unsafe_allow_html=True)
    st.info(f"**{selected_model_name}**")
    st.metric("Status", "Ready for Prediction" if uploaded_file else "Awaiting Data")


# Process uploaded file
if uploaded_file is not None:
    try:
        # Load data
        df = pd.read_csv(uploaded_file)
        
        st.markdown("---")
        st.markdown('<p class="sub-header">📊 Data Preview</p>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Rows", df.shape[0])
        with col2:
            st.metric("Total Columns", df.shape[1])
        with col3:
            st.metric("Missing Values", df.isnull().sum().sum())
        
        with st.expander("👁️ View Uploaded Data"):
            st.dataframe(df.head(20), use_container_width=True)
        
        # Identify target column
        possible_targets = ['Approved', 'Label', 'label', 'target', 'Target', 'Class', 'class']
        target_col = None
        
        for col in possible_targets:
            if col in df.columns:
                target_col = col
                break
        
        if target_col is None:
            target_col = df.columns[-1]
        
        st.info(f"🎯 Detected target column: **{target_col}**")
        
        # Prepare features and target
        X_test = df.drop(columns=[target_col])
        y_test = df[target_col]
        
        # Handle categorical variables
        categorical_cols = X_test.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            le = LabelEncoder()
            X_test[col] = le.fit_transform(X_test[col].astype(str))
        
        # Fill missing values
        X_test = X_test.fillna(X_test.mean())
        
        # Encode target if needed
        if y_test.dtype == 'object':
            le_target = LabelEncoder()
            y_test = le_target.fit_transform(y_test)
        
        # Load selected model
        model_path = f'model/{model_options[selected_model_name]}'
        
        if not os.path.exists(model_path):
            st.error(f"❌ Model file not found: {model_path}")
            st.info("⚠️ Please ensure models are trained and saved in the 'model/' directory")
        else:
            with open(model_path, 'rb') as f:
                model = pickle.load(f)
            
            # Make predictions
            with st.spinner(f"🔄 Running {selected_model_name}..."):
                # Handle scaling for models that need it
                if selected_model_name in ['Logistic Regression', 'K-Nearest Neighbors (KNN)', 'Naive Bayes']:
                    scaler_path = 'model/scaler.pkl'
                    if os.path.exists(scaler_path):
                        with open(scaler_path, 'rb') as f:
                            scaler = pickle.load(f)
                        X_test_scaled = scaler.transform(X_test)
                        y_pred = model.predict(X_test_scaled)
                        y_pred_proba = model.predict_proba(X_test_scaled)[:, 1] if hasattr(model, 'predict_proba') else y_pred
                    else:
                        y_pred = model.predict(X_test)
                        y_pred_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, 'predict_proba') else y_pred
                else:
                    y_pred = model.predict(X_test)
                    y_pred_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, 'predict_proba') else y_pred
            
            st.success(f"✅ Predictions completed using {selected_model_name}!")
            
            # Calculate metrics
            st.markdown("---")
            st.markdown('<p class="sub-header">📈 Model Performance Metrics</p>', unsafe_allow_html=True)
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
            recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
            f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
            mcc = matthews_corrcoef(y_test, y_pred)
            
            try:
                if len(np.unique(y_test)) == 2:
                    auc = roc_auc_score(y_test, y_pred_proba)
                else:
                    auc = 0.0
            except:
                auc = 0.0
            
            # Display metrics in columns
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("🎯 Accuracy", f"{accuracy:.4f}", help="Proportion of correct predictions")
                st.metric("📊 AUC Score", f"{auc:.4f}", help="Area Under the ROC Curve")
            
            with col2:
                st.metric("🎲 Precision", f"{precision:.4f}", help="Proportion of positive predictions that are correct")
                st.metric("🔍 Recall", f"{recall:.4f}", help="Proportion of actual positives identified correctly")
            
            with col3:
                st.metric("⚖️ F1 Score", f"{f1:.4f}", help="Harmonic mean of precision and recall")
                st.metric("🔢 MCC Score", f"{mcc:.4f}", help="Matthews Correlation Coefficient")
            
            # Confusion Matrix
            st.markdown("---")
            st.markdown('<p class="sub-header">🔲 Confusion Matrix</p>', unsafe_allow_html=True)
            
            cm = confusion_matrix(y_test, y_pred)
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Create heatmap
                fig = ff.create_annotated_heatmap(
                    cm,
                    x=['Predicted 0', 'Predicted 1'],
                    y=['Actual 0', 'Actual 1'],
                    colorscale='Blues',
                    showscale=True
                )
                fig.update_layout(
                    title=f'Confusion Matrix - {selected_model_name}',
                    xaxis_title='Predicted Label',
                    yaxis_title='Actual Label',
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("#### Matrix Values")
                st.write(f"**True Negatives (TN):** {cm[0][0]}")
                st.write(f"**False Positives (FP):** {cm[0][1]}")
                st.write(f"**False Negatives (FN):** {cm[1][0]}")
                st.write(f"**True Positives (TP):** {cm[1][1]}")
                
                total = cm.sum()
                st.markdown("---")
                st.write(f"**Total Predictions:** {total}")
                st.write(f"**Correct:** {cm[0][0] + cm[1][1]} ({((cm[0][0] + cm[1][1])/total*100):.2f}%)")
                st.write(f"**Incorrect:** {cm[0][1] + cm[1][0]} ({((cm[0][1] + cm[1][0])/total*100):.2f}%)")
            
            # Classification Report
            st.markdown("---")
            st.markdown('<p class="sub-header">📋 Classification Report</p>', unsafe_allow_html=True)
            
            report = classification_report(y_test, y_pred, output_dict=True)
            report_df = pd.DataFrame(report).transpose()
            
            st.dataframe(
                report_df.style.background_gradient(cmap='RdYlGn', subset=['precision', 'recall', 'f1-score']),
                use_container_width=True
            )
            
            # Predictions download
            st.markdown("---")
            st.markdown('<p class="sub-header">💾 Download Predictions</p>', unsafe_allow_html=True)
            
            results_df = df.copy()
            results_df['Predicted_Label'] = y_pred
            results_df['Prediction_Probability'] = y_pred_proba
            
            csv = results_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Predictions as CSV",
                data=csv,
                file_name=f"{selected_model_name.lower().replace(' ', '_')}_predictions.csv",
                mime="text/csv"
            )
            
    except Exception as e:
        st.error(f"❌ Error processing file: {str(e)}")
        st.info("Please ensure your CSV file has the correct format and features.")

else:
    st.info("👆 Please upload a CSV file to begin prediction and evaluation")
    
    # Show sample format
    st.markdown("---")
    st.markdown('<p class="sub-header">📋 Expected Data Format</p>', unsafe_allow_html=True)
    
    st.write("""
    Your CSV file should contain:
    - All feature columns used during training
    - A target/label column for evaluation
    - Numerical or categorical values (will be encoded automatically)
    """)


# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; padding: 20px;'>
    <p>🎓 BITS Pilani M.Tech (AIML/DSE) - Machine Learning Assignment 2</p>
    <p>Built with ❤️ using Streamlit | 6 Classification Models</p>
</div>
""", unsafe_allow_html=True)
