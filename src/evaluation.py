import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os

def entropy_only_predict(space_entropy):
    # Rule based on space entropy
    if space_entropy < 40:
        return 0 # Weak
    elif space_entropy < 70:
        return 1 # Medium
    else:
        return 2 # Strong

def evaluate_models():
    if not os.path.exists('test_data.csv'):
        print("test_data.csv not found. Please run model_training.py first.")
        return
        
    print("Loading test dataset and models...")
    df = pd.read_csv('test_data.csv')
    
    X_test = df.drop(columns=['password', 'label'])
    y_test = df['label']
    
    lr_model = joblib.load('lr_model.pkl')
    rf_model = joblib.load('rf_model.pkl')
    
    # 1. Entropy-only predictions
    print("\n--- Entropy-Only Model ---")
    y_pred_entropy = X_test['space_entropy'].apply(entropy_only_predict)
    print_metrics(y_test, y_pred_entropy, "Entropy-Only")
    plot_confusion_matrix(y_test, y_pred_entropy, "Entropy-Only", "cm_entropy.png")
    
    # 2. Logistic Regression predictions
    print("\n--- Logistic Regression Model ---")
    y_pred_lr = lr_model.predict(X_test)
    print_metrics(y_test, y_pred_lr, "Logistic Regression")
    plot_confusion_matrix(y_test, y_pred_lr, "Logistic Regression", "cm_lr.png")
    
    # 3. Random Forest predictions
    print("\n--- Random Forest Model ---")
    y_pred_rf = rf_model.predict(X_test)
    print_metrics(y_test, y_pred_rf, "Random Forest")
    plot_confusion_matrix(y_test, y_pred_rf, "Random Forest", "cm_rf.png")
    
    print("\nEvaluation completed. Confusion matrices saved to current directory.")

def print_metrics(y_true, y_pred, model_name):
    # Use macro average for multiclass
    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, average='macro', zero_division=0)
    rec = recall_score(y_true, y_pred, average='macro', zero_division=0)
    f1 = f1_score(y_true, y_pred, average='macro', zero_division=0)
    
    print(f"Accuracy : {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall   : {rec:.4f}")
    print(f"F1-Score : {f1:.4f}")

def plot_confusion_matrix(y_true, y_pred, title, filename):
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 4))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Weak', 'Medium', 'Strong'], yticklabels=['Weak', 'Medium', 'Strong'])
    plt.title(f'Confusion Matrix: {title}')
    plt.ylabel('Actual Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

if __name__ == "__main__":
    evaluate_models()
