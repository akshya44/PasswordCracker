import os
import sys
import math
import hashlib
import joblib
import pandas as pd
import zxcvbn
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QPushButton, QTextEdit, 
    QGroupBox, QProgressBar, QGridLayout, QFrame
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont

from src.features import extract_features
from src.evaluation import entropy_only_predict

class PasswordAssessmentApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SOC THREAT INTELLIGENCE | PassGuard Terminal v2.0")
        self.resize(1000, 850)
        
        # Hardcore Cybersecurity Terminal Theme (QSS)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #050505;
            }
            QGroupBox {
                border: 1px solid #1f2937;
                border-top: 2px solid #00ffcc;
                margin-top: 15px;
                background-color: #0a0a0a;
                color: #00ffcc;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #00ffcc;
                font-weight: bold;
                text-transform: uppercase;
                font-family: 'Consolas', monospace;
            }
            QLabel {
                color: #9ca3af;
                font-family: 'Consolas', monospace;
            }
            QLineEdit {
                background-color: #000000;
                border: 1px solid #1f2937;
                border-bottom: 2px solid #00ffcc;
                color: #00ffcc;
                padding: 10px;
                font-family: 'Consolas', monospace;
                font-size: 16px;
                selection-background-color: #00ffcc;
                selection-color: #000000;
            }
            QLineEdit:focus {
                border: 1px solid #00ffcc;
            }
            QPushButton {
                background-color: rgba(0, 255, 204, 0.1);
                color: #00ffcc;
                border: 1px solid #00ffcc;
                padding: 10px;
                font-family: 'Consolas', monospace;
                font-weight: bold;
                font-size: 14px;
                text-transform: uppercase;
                min-width: 150px;
            }
            QPushButton:hover {
                background-color: #00ffcc;
                color: #000000;
            }
            QPushButton:pressed {
                background-color: #00ccaa;
            }
            QTextEdit {
                background-color: #000000;
                color: #00ffcc;
                border: 1px solid #1f2937;
                padding: 10px;
                font-family: 'Consolas', monospace;
            }
            QProgressBar {
                border: 1px solid #1f2937;
                background-color: #000000;
                text-align: center;
                color: white;
            }
            QProgressBar::chunk {
                background-color: #00ffcc;
            }
        """)
        
        self.rf_model = None
        self.load_models()
        self.init_ui()

    def load_models(self):
        try:
            if os.path.exists('rf_model.pkl'):
                self.rf_model = joblib.load('rf_model.pkl')
        except Exception as e:
            print(f"Error loading models: {e}")

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Header / Title Frame
        header_frame = QFrame()
        header_frame.setStyleSheet("background-color: #0a0a0a; border: 1px solid #1f2937;")
        header_layout = QVBoxLayout(header_frame)
        
        title = QLabel("> TERMINAL SECURE CONNECTION ESTABLISHED. SYS_READY.")
        title.setFont(QFont("Consolas", 14, QFont.Weight.Bold))
        title.setStyleSheet("color: #00ffcc; border: none;")
        
        subtitle = QLabel("PASSGUARD INTELLIGENCE PLATFORM v2.0 - MACHINE LEARNING & HEURISTICS")
        subtitle.setFont(QFont("Consolas", 10))
        subtitle.setStyleSheet("color: #6b7280; border: none;")
        
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        main_layout.addWidget(header_frame)
        
        # Input Area
        input_layout = QHBoxLayout()
        input_label = QLabel("TARGET_PAYLOAD:")
        input_label.setFont(QFont("Consolas", 12, QFont.Weight.Bold))
        input_label.setStyleSheet("color: #00ffcc;")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Inject sequence string here...")
        
        self.eval_btn = QPushButton("EXECUTE SCAN")
        self.eval_btn.clicked.connect(self.simulate_scan)
        
        input_layout.addWidget(input_label)
        input_layout.addWidget(self.password_input)
        input_layout.addWidget(self.eval_btn)
        main_layout.addLayout(input_layout)
        
        # Top-Level Intelligence Blocks
        intel_layout = QHBoxLayout()
        
        # Threat Classification
        self.threat_group = QGroupBox("Final System Verdict")
        threat_vlayout = QVBoxLayout()
        self.final_result_lbl = QLabel("AWAITING...")
        self.final_result_lbl.setFont(QFont("Consolas", 24, QFont.Weight.Bold))
        self.final_result_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.final_result_lbl.setStyleSheet("color: #4b5563;")
        
        self.score_bar = QProgressBar()
        self.score_bar.setTextVisible(False)
        self.score_bar.setFixedHeight(8)
        
        threat_vlayout.addWidget(self.final_result_lbl)
        threat_vlayout.addWidget(self.score_bar)
        self.threat_group.setLayout(threat_vlayout)
        intel_layout.addWidget(self.threat_group, 3)
        
        # Cryptographic Signatures
        self.crypto_group = QGroupBox("Cryptographic Fingerprint")
        crypto_vlayout = QVBoxLayout()
        
        self.md5_lbl = QLabel("MD5: -")
        self.md5_lbl.setFont(QFont("Consolas", 9))
        self.md5_lbl.setStyleSheet("color: #9ca3af;")
        
        self.sha_lbl = QLabel("SHA256: -")
        self.sha_lbl.setFont(QFont("Consolas", 9))
        self.sha_lbl.setStyleSheet("color: #9ca3af;")
        
        crypto_vlayout.addWidget(self.md5_lbl)
        crypto_vlayout.addWidget(self.sha_lbl)
        self.crypto_group.setLayout(crypto_vlayout)
        intel_layout.addWidget(self.crypto_group, 4)
        
        main_layout.addLayout(intel_layout)

        # Content Grid
        content_layout = QHBoxLayout()
        
        # Left Panel (Features & Engines)
        left_layout = QVBoxLayout()
        
        self.engines_group = QGroupBox("Neural Engine Deltas")
        engines_grid = QGridLayout()
        self.val_entropy = QLabel("Standby")
        self.val_ml = QLabel("Standby")
        self.val_zx = QLabel("Standby")
        
        engines_grid.addWidget(QLabel("Mathematical Rule Score:"), 0, 0)
        engines_grid.addWidget(self.val_entropy, 0, 1)
        engines_grid.addWidget(QLabel("Scikit Random Forest:"), 1, 0)
        engines_grid.addWidget(self.val_ml, 1, 1)
        engines_grid.addWidget(QLabel("Zxcvbn Heuristic Level:"), 2, 0)
        engines_grid.addWidget(self.val_zx, 2, 1)
        
        for i in range(3):
            engines_grid.itemAtPosition(i, 0).widget().setStyleSheet("color: #6b7280; font-weight: bold;")
            engines_grid.itemAtPosition(i, 1).widget().setStyleSheet("color: #ffffff; font-weight: bold;")
        self.engines_group.setLayout(engines_grid)
        left_layout.addWidget(self.engines_group)

        self.features_group = QGroupBox("Structural Extracted Vectors")
        features_grid = QGridLayout()
        self.feature_labels = {}
        feature_names = [
            ("Length", "length"), ("Shannon Entropy", "shannon_entropy"), 
            ("Space Entropy", "space_entropy"), ("Repetitions", "repetition_count"), 
            ("Sequences", "sequential_count"), ("Uniques", "unique_chars")
        ]
        
        for i, (display_name, key) in enumerate(feature_names):
            lbl_name = QLabel(f"{display_name.upper()}:")
            lbl_name.setStyleSheet("color: #6b7280;")
            lbl_val = QLabel("-")
            lbl_val.setStyleSheet("color: #00ffcc; font-weight: bold;")
            features_grid.addWidget(lbl_name, i//2, (i%2)*2)
            features_grid.addWidget(lbl_val, i//2, (i%2)*2 + 1)
            self.feature_labels[key] = lbl_val
            
        self.features_group.setLayout(features_grid)
        left_layout.addWidget(self.features_group)
        
        content_layout.addLayout(left_layout, 1)
        
        # Right Panel (Crack Estimates & Logs)
        right_layout = QVBoxLayout()
        
        self.estimates_group = QGroupBox("Penetration Timelines (Zxcvbn)")
        estimates_grid = QGridLayout()
        self.time_offline_fast = QLabel("-")
        self.time_offline_slow = QLabel("-")
        self.time_online = QLabel("-")
        
        estimates_grid.addWidget(QLabel("Offline Fast Hashing (10B/s):"), 0, 0)
        estimates_grid.addWidget(self.time_offline_fast, 0, 1)
        estimates_grid.addWidget(QLabel("Offline Slow Hashing (Bcrypt):"), 1, 0)
        estimates_grid.addWidget(self.time_offline_slow, 1, 1)
        estimates_grid.addWidget(QLabel("Online Throttled (100/hr):"), 2, 0)
        estimates_grid.addWidget(self.time_online, 2, 1)
        
        for i in range(3):
            estimates_grid.itemAtPosition(i, 1).widget().setStyleSheet("color: #fbbf24; font-weight: bold;")
        self.estimates_group.setLayout(estimates_grid)
        right_layout.addWidget(self.estimates_group)
        
        self.log_group = QGroupBox("Operational Diagnostic Logs")
        log_layout = QVBoxLayout()
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setStyleSheet("""
            background-color: #000000;
            color: #d1d5db;
            border: 1px solid #1f2937;
            font-size: 12px;
            font-family: 'Consolas', monospace;
        """)
        log_layout.addWidget(self.log_text)
        self.log_group.setLayout(log_layout)
        right_layout.addWidget(self.log_group)
        
        content_layout.addLayout(right_layout, 1)
        main_layout.addLayout(content_layout)
        central_widget.setLayout(main_layout)
        
        self.log("SYSTEM INITIALIZED. AWAITING PAYLOAD INJECTION.")

    def log(self, text, color="#00ffcc"):
        current = self.log_text.toHtml()
        self.log_text.setHtml(current + f"<br><span style='color: {color};'>[{pd.Timestamp.now().strftime('%H:%M:%S')}] {text}</span>")
        self.log_text.verticalScrollBar().setValue(self.log_text.verticalScrollBar().maximum())

    def simulate_scan(self):
        password = self.password_input.text()
        if not password:
            return
            
        self.eval_btn.setEnabled(False)
        self.eval_btn.setText("ANALYZING...")
        self.log("INITIATING EXTENSIVE TARGET SCAN...", color="#fbbf24")
        
        # Simulate satisfying delay
        QTimer.singleShot(600, self.evaluate_password)

    def evaluate_password(self):
        self.eval_btn.setEnabled(True)
        self.eval_btn.setText("EXECUTE SCAN")
        password = self.password_input.text()
            
        try:
            # Cryptographic Hashes
            self.md5_lbl.setText(f"MD5: {hashlib.md5(password.encode()).hexdigest()}")
            self.sha_lbl.setText(f"SHA256: {hashlib.sha256(password.encode()).hexdigest()}")
            self.log("CRYPTOGRAPHIC SIGNATURES GENERATED.", color="#9ca3af")
            
            # Extract Structural Features
            features = extract_features(password)
            self.feature_labels['length'].setText(str(features['length']))
            self.feature_labels['shannon_entropy'].setText(f"{features['shannon_entropy']:.2f}")
            self.feature_labels['space_entropy'].setText(f"{features['space_entropy']:.2f}")
            self.feature_labels['repetition_count'].setText(str(features['repetition_count']))
            self.feature_labels['sequential_count'].setText(str(features['sequential_count']))
            self.feature_labels['unique_chars'].setText(str(features['unique_chars']))
            
            # Prepare ML DataFrame
            feature_cols = ['length', 'num_lowercase', 'num_uppercase', 'num_digits', 
                            'num_specials', 'shannon_entropy', 'space_entropy', 
                            'repetition_count', 'sequential_count', 'unique_chars']
            feature_values = {k: [features.get(k, 0)] for k in feature_cols}
            features_df = pd.DataFrame(feature_values)
            
            # Entropy Prediction
            entropy_pred = entropy_only_predict(features['space_entropy'])
            self.val_entropy.setText(self.label_to_text(entropy_pred))
            
            # Zxcvbn Heuristic Scan
            zx_result = zxcvbn.zxcvbn(password)
            crack_times = zx_result.get('crack_times_display', {})
            self.val_zx.setText(f"Level {zx_result.get('score', 0)}")
            
            self.time_offline_fast.setText(crack_times.get('offline_fast_hashing_1e10_per_second', 'Unknown').upper())
            self.time_offline_slow.setText(crack_times.get('offline_slow_hashing_1e4_per_second', 'Unknown').upper())
            self.time_online.setText(crack_times.get('online_throttling_100_per_hour', 'Unknown').upper())
            
            for match in zx_result.get('sequence', []):
                pat = match.get('pattern', 'unknown')
                token = match.get('token', '')
                self.log(f"Zxcvbn Hit >> Type: {pat.upper()} | Token: '{token}'", color="#f87171")
            
            # ML Model Prediction (Random Forest)
            rf_pred = None
            if self.rf_model:
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    rf_pred = self.rf_model.predict(features_df)[0]
                self.val_ml.setText(self.label_to_text(rf_pred))
                self.val_ml.setStyleSheet("color: #00ffcc;")
            else:
                self.val_ml.setText("OFFLINE")
                self.val_ml.setStyleSheet("color: #ef4444;")
                
            # Hybrid Calculation
            final_pred = rf_pred if rf_pred is not None else entropy_pred
            
            # Update Progress Bar and Verdict
            if final_pred == 0:
                self.score_bar.setValue(25)
                self.score_bar.setStyleSheet("QProgressBar::chunk { background-color: #ef4444; }")
                self.final_result_lbl.setText("CRITICAL / BREACH LIKELY")
                self.final_result_lbl.setStyleSheet("color: #ef4444;")
                self.log("VERDICT: SEQUENCE IS CRITICALLY VULNERABLE.", color="#ef4444")
            elif final_pred == 1:
                self.score_bar.setValue(50)
                self.score_bar.setStyleSheet("QProgressBar::chunk { background-color: #f59e0b; }")
                self.final_result_lbl.setText("ELEVATED / VULNERABLE")
                self.final_result_lbl.setStyleSheet("color: #f59e0b;")
                self.log("VERDICT: SEQUENCE HAS ELEVATED RISK FACTORS.", color="#f59e0b")
            else:
                self.score_bar.setValue(100)
                self.score_bar.setStyleSheet("QProgressBar::chunk { background-color: #10b981; }")
                self.final_result_lbl.setText("SECURE / OPERATIONAL")
                self.final_result_lbl.setStyleSheet("color: #10b981;")
                self.log("VERDICT: SEQUENCE ACCEPTED. NO MAJOR VULNERABILITIES.", color="#10b981")
                
            # Discrepancies & Recommendations
            if rf_pred is not None and rf_pred < entropy_pred:
                self.log("[!] OVERRIDE: Scikit-learn detected human behavioral predictability. Score downgraded.", color="#f59e0b")
                
            if features['length'] < 10:
                self.log("SYS_DIRECTIVE: Pad sequence length to >= 10 bytes.", color="#ef4444")
            if features['num_uppercase'] == 0:
                self.log("SYS_DIRECTIVE: Inject uppercase ASCII variables.", color="#ef4444")
            if features['num_specials'] == 0:
                self.log("SYS_DIRECTIVE: Inject symbolic characters (!@#$) to disrupt dictionary scans.", color="#ef4444")
            if features['sequential_count'] > 0:
                self.log("SYS_DIRECTIVE: Remove predictable keyboard sequences.", color="#f59e0b")
                
        except Exception as e:
            self.log(f"FATAL EXCEPTION: {str(e)}", color="#ef4444")

    def label_to_text(self, label):
        if label == 0: return "CRITICAL"
        elif label == 1: return "ELEVATED"
        else: return "SECURE"
