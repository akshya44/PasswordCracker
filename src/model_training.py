import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def train_models():
    if not os.path.exists('labeled_passwords.csv'):
        print("Dataset not found. Please run data_prep.py first.")
        return
        
    print("Loading dataset...")
    df = pd.read_csv('labeled_passwords.csv')
    
    # Exclude non-numeric/non-feature columns
    X = df.drop(columns=['password', 'label'])
    y = df['label']
    
    print("Splitting dataset into train/test sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Save test set for later evaluation
    test_df = pd.concat([X_test, y_test, df.loc[X_test.index, 'password']], axis=1)
    test_df.to_csv('test_data.csv', index=False)
    
    print("Training Logistic Regression Model...")
    lr_model = LogisticRegression(max_iter=1000, random_state=42)
    lr_model.fit(X_train, y_train)
    joblib.dump(lr_model, 'lr_model.pkl')
    print("Logistic Regression Model saved to lr_model.pkl")
    
    print("Training Random Forest Classifier...")
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    joblib.dump(rf_model, 'rf_model.pkl')
    print("Random Forest Model saved to rf_model.pkl")
    
    print("Model training completed successfully!")

if __name__ == "__main__":
    train_models()
