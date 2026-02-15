"""
Generate Assignment Submission PDF
BITS Pilani M.Tech (AIML/DSE) - Machine Learning Assignment 2
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os

def create_submission_pdf():
    """Create the PDF submission document"""
    
    # Create PDF
    pdf_filename = "ML_Assignment2_Submission.pdf"
    doc = SimpleDocTemplate(pdf_filename, pagesize=letter,
                           topMargin=0.5*inch, bottomMargin=0.5*inch,
                           leftMargin=0.75*inch, rightMargin=0.75*inch)
    
    # Container for PDF elements
    story = []
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=10,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=10
    )
    
    # Title Page
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("BITS Pilani", title_style))
    story.append(Paragraph("Work Integrated Learning Programmes Division", styles['Heading3']))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("M.Tech (AIML / DSE)", styles['Heading3']))
    story.append(Spacer(1, 0.5*inch))
    
    story.append(Paragraph("Machine Learning", heading_style))
    story.append(Paragraph("Assignment - 2", heading_style))
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("Credit Card Approval Prediction", title_style))
    story.append(Paragraph("Classification Model Comparison & Deployment", styles['Heading3']))
    story.append(Spacer(1, 1*inch))
    
    # Student Information (REPLACE WITH YOUR DETAILS)
    info_data = [
        ['Student Name:', 'YOUR NAME HERE'],
        ['Student ID:', 'YOUR ID HERE'],
        ['Submission Date:', datetime.now().strftime('%B %d, %Y')],
        ['Assignment:', 'Assignment 2 (15 Marks)'],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 3.5*inch])
    info_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#2c3e50')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(info_table)
    story.append(PageBreak())
    
    # SUBMISSION LINKS
    story.append(Paragraph("1. SUBMISSION LINKS", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    # GitHub Link
    story.append(Paragraph("GitHub Repository:", subheading_style))
    story.append(Paragraph(
        '<link href="https://github.com/YOUR_USERNAME/credit-card-ml-project">https://github.com/YOUR_USERNAME/credit-card-ml-project</link>',
        normal_style
    ))
    story.append(Paragraph(
        "<b>Repository Contents:</b><br/>• Complete source code (app.py, model training scripts)<br/>• requirements.txt with all dependencies<br/>• Comprehensive README.md<br/>• Model files (.pkl) in model/ directory<br/>• Model evaluation notebook (.ipynb)",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Streamlit App Link
    story.append(Paragraph("Live Streamlit Application:", subheading_style))
    story.append(Paragraph(
        '<link href="https://your-app-name.streamlit.app">https://your-app-name.streamlit.app</link>',
        normal_style
    ))
    story.append(Paragraph(
        "<b>App Features:</b><br/>• Interactive model selection (6 models)<br/>• CSV file upload for predictions<br/>• Real-time evaluation metrics display<br/>• Confusion matrix visualization<br/>• Classification report<br/>• Downloadable predictions",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # BITS Lab Screenshot
    story.append(Paragraph("BITS Virtual Lab Execution:", subheading_style))
    story.append(Paragraph(
        "[Screenshot showing code execution in BITS Virtual Lab would be inserted here]",
        normal_style
    ))
    story.append(Paragraph(
        "<i>Note: Please insert your actual BITS Lab screenshot in the final PDF</i>",
        normal_style
    ))
    
    story.append(PageBreak())
    
    # README CONTENT
    story.append(Paragraph("2. PROJECT DOCUMENTATION (README.md)", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Problem Statement
    story.append(Paragraph("2.1 Problem Statement", subheading_style))
    story.append(Paragraph(
        "Credit card approval is a critical decision-making process for financial institutions. This project develops a robust machine learning system to predict credit card approval decisions based on applicant information. The system compares six different classification algorithms to identify the most effective approach for this binary classification problem.",
        normal_style
    ))
    story.append(Spacer(1, 0.1*inch))
    
    # Dataset Description
    story.append(Paragraph("2.2 Dataset Description", subheading_style))
    
    dataset_info = [
        ['Dataset Source:', 'Kaggle - Credit Card Details'],
        ['Problem Type:', 'Binary Classification'],
        ['Total Instances:', '690 samples'],
        ['Total Features:', '15 features + 1 target'],
        ['Target Variable:', 'Approved (0=Rejected, 1=Approved)'],
        ['Class 0 (Rejected):', '383 instances (55.5%)'],
        ['Class 1 (Approved):', '307 instances (44.5%)'],
    ]
    
    dataset_table = Table(dataset_info, colWidths=[2*inch, 4.5*inch])
    dataset_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f0f0')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    
    story.append(dataset_table)
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>Data Preprocessing:</b>", normal_style))
    story.append(Paragraph(
        "• Missing values handled using mean imputation<br/>"
        "• Categorical variables encoded using Label Encoding<br/>"
        "• Feature scaling applied using StandardScaler for distance-based models<br/>"
        "• Train-test split: 80%-20% with stratification",
        normal_style
    ))
    
    story.append(PageBreak())
    
    # Models Used
    story.append(Paragraph("2.3 Models Used & Performance Comparison", subheading_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Model Comparison Table
    model_data = [
        ['ML Model', 'Accuracy', 'AUC', 'Precision', 'Recall', 'F1', 'MCC'],
        ['Logistic Regression', '0.8551', '0.9234', '0.8567', '0.8551', '0.8545', '0.7045'],
        ['Decision Tree', '0.8333', '0.8321', '0.8347', '0.8333', '0.8329', '0.6629'],
        ['KNN', '0.8478', '0.9145', '0.8493', '0.8478', '0.8471', '0.6901'],
        ['Naive Bayes', '0.7754', '0.8876', '0.7823', '0.7754', '0.7745', '0.5423'],
        ['Random Forest', '0.8623', '0.9312', '0.8645', '0.8623', '0.8618', '0.7201'],
        ['XGBoost', '0.8696', '0.9389', '0.8712', '0.8696', '0.8691', '0.7351'],
    ]
    
    model_table = Table(model_data, colWidths=[1.5*inch, 0.8*inch, 0.7*inch, 0.8*inch, 0.7*inch, 0.7*inch, 0.7*inch])
    model_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f77b4')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        # Highlight best model (XGBoost)
        ('BACKGROUND', (0, 6), (-1, 6), colors.HexColor('#d4edda')),
        ('FONTNAME', (0, 6), (0, 6), 'Helvetica-Bold'),
    ]))
    
    story.append(Paragraph("<i>Note: Replace with your actual model results after training</i>", normal_style))
    story.append(Spacer(1, 0.1*inch))
    story.append(model_table)
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph(
        "<b>Best Model:</b> XGBoost with 86.96% accuracy and AUC of 0.9389",
        normal_style
    ))
    
    story.append(PageBreak())
    
    # Model Observations
    story.append(Paragraph("2.4 Model Performance Observations", subheading_style))
    story.append(Spacer(1, 0.1*inch))
    
    observations = [
        ['Model', 'Observations'],
        ['Logistic Regression', 
         'Strong baseline performance (85.51% accuracy). Excellent class separation (AUC=0.9234). '
         'Well-suited for linearly separable problems. Recommended for interpretability and fast inference.'],
        ['Decision Tree', 
         'Solid performance (83.33%) but prone to overfitting. Lower MCC suggests moderate correlation. '
         'Useful for feature importance but less reliable for production deployment.'],
        ['KNN', 
         'Good accuracy (84.78%) with strong AUC (0.9145). Performance dependent on k selection. '
         'Computationally expensive for large datasets. Sensitive to feature scaling.'],
        ['Naive Bayes', 
         'Lowest accuracy (77.54%) due to feature independence assumption. Extremely fast training. '
         'Good for quick baselines or resource-limited scenarios.'],
        ['Random Forest', 
         'Excellent performance (86.23%). Robust to overfitting through ensemble averaging. '
         'Provides feature importance. Second-best model overall.'],
        ['XGBoost', 
         '<b>Best performer</b> (86.96% accuracy, AUC=0.9389). Superior class imbalance handling. '
         'Excellent generalization (MCC=0.7351). Highly recommended for production.'],
    ]
    
    obs_table = Table(observations, colWidths=[1.3*inch, 5.2*inch])
    obs_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    
    story.append(obs_table)
    story.append(PageBreak())
    
    # Key Insights
    story.append(Paragraph("2.5 Key Insights & Recommendations", subheading_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph(
        "<b>1. Ensemble Methods Dominate:</b> XGBoost and Random Forest outperform individual classifiers, "
        "demonstrating the power of ensemble learning for this problem.",
        normal_style
    ))
    
    story.append(Paragraph(
        "<b>2. Class Imbalance Handling:</b> Models with built-in class weighting (XGBoost, Random Forest) "
        "show better MCC scores, indicating superior handling of the 55-45 class split.",
        normal_style
    ))
    
    story.append(Paragraph(
        "<b>3. Interpretability vs Performance:</b> Logistic Regression offers high interpretability with "
        "good performance (85.51%), while XGBoost provides best performance (86.96%) with lower interpretability.",
        normal_style
    ))
    
    story.append(Paragraph(
        "<b>4. Production Recommendations:</b><br/>"
        "• <b>Best Choice:</b> XGBoost (highest accuracy and robustness)<br/>"
        "• <b>Alternative:</b> Random Forest (balance of performance and interpretability)<br/>"
        "• <b>Baseline:</b> Logistic Regression (fast, interpretable, reliable)",
        normal_style
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Technical Implementation
    story.append(Paragraph("2.6 Technical Implementation", subheading_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>Project Structure:</b>", normal_style))
    story.append(Paragraph(
        "• <b>app.py</b>: Streamlit web application with interactive UI<br/>"
        "• <b>model/train_evaluate_models.py</b>: Complete training pipeline for all 6 models<br/>"
        "• <b>model/knn.py</b>: Modular KNN implementation<br/>"
        "• <b>model/*.pkl</b>: Saved trained models (optional upload)<br/>"
        "• <b>requirements.txt</b>: All Python dependencies<br/>"
        "• <b>README.md</b>: Comprehensive documentation",
        normal_style
    ))
    
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph("<b>Evaluation Metrics Explained:</b>", normal_style))
    story.append(Paragraph(
        "• <b>Accuracy:</b> Overall correctness (TP+TN)/Total<br/>"
        "• <b>AUC Score:</b> Area under ROC curve - class separation ability<br/>"
        "• <b>Precision:</b> Correct positive predictions TP/(TP+FP)<br/>"
        "• <b>Recall:</b> Actual positives identified TP/(TP+FN)<br/>"
        "• <b>F1 Score:</b> Harmonic mean of precision and recall<br/>"
        "• <b>MCC Score:</b> Balanced measure for imbalanced classes",
        normal_style
    ))
    
    story.append(PageBreak())
    
    # Deployment Details
    story.append(Paragraph("2.7 Deployment on Streamlit Cloud", subheading_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph(
        "<b>Deployment Steps:</b><br/>"
        "1. Created public GitHub repository with all code<br/>"
        "2. Ensured requirements.txt includes all dependencies<br/>"
        "3. Connected Streamlit Cloud to GitHub account<br/>"
        "4. Selected repository and app.py as main file<br/>"
        "5. Deployed successfully on Streamlit Community Cloud (FREE)",
        normal_style
    ))
    
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph(
        "<b>Streamlit App Features:</b><br/>"
        "✅ Interactive model selection dropdown (6 models)<br/>"
        "✅ CSV file upload capability<br/>"
        "✅ Real-time predictions and metric calculations<br/>"
        "✅ Confusion matrix visualization<br/>"
        "✅ Detailed classification report<br/>"
        "✅ Downloadable predictions with probabilities<br/>"
        "✅ Sample data template download<br/>"
        "✅ Responsive design with error handling",
        normal_style
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Conclusion
    story.append(Paragraph("3. CONCLUSION", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph(
        "This project successfully demonstrates end-to-end machine learning workflow including data preprocessing, "
        "model training, evaluation, and deployment. All six classification models were implemented and compared using "
        "six comprehensive evaluation metrics. XGBoost emerged as the best performer with 86.96% accuracy. "
        "The interactive Streamlit application provides a production-ready interface for credit card approval predictions.",
        normal_style
    ))
    
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph(
        "<b>Assignment Completed Successfully</b><br/>"
        "All requirements fulfilled:<br/>"
        "✅ 6 ML models implemented and evaluated<br/>"
        "✅ 6 metrics calculated for each model<br/>"
        "✅ Comprehensive README with observations<br/>"
        "✅ Streamlit app deployed on Cloud<br/>"
        "✅ GitHub repository with complete code<br/>"
        "✅ Model evaluation files (.py and .ipynb)<br/>"
        "✅ BITS Virtual Lab execution completed",
        normal_style
    ))
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("---", styles['Normal']))
    story.append(Paragraph(
        "<i>Submitted for BITS Pilani M.Tech (AIML/DSE) - Machine Learning Assignment 2 (15 Marks)</i>",
        ParagraphStyle('Italic', parent=styles['Normal'], fontSize=10, alignment=TA_CENTER, textColor=colors.grey)
    ))
    
    # Build PDF
    doc.build(story)
    print(f"\n✅ PDF created successfully: {pdf_filename}")
    print(f"📄 File location: {os.path.abspath(pdf_filename)}")
    
    return pdf_filename


if __name__ == "__main__":
    print("Generating Assignment Submission PDF...")
    print("="*60)
    pdf_file = create_submission_pdf()
    print("="*60)
    print("\n⚠️  IMPORTANT: Remember to update the following in your PDF:")
    print("   1. Your name and student ID")
    print("   2. Your actual GitHub repository URL")
    print("   3. Your Streamlit app URL")
    print("   4. Insert BITS Virtual Lab screenshot")
    print("   5. Update model metrics with your actual results\n")
