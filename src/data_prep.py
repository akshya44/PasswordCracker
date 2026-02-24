import random
import string
import pandas as pd
import zxcvbn
from features import extract_features

def generate_random_password(length, use_lower, use_upper, use_digits, use_special):
    chars = ""
    if use_lower: chars += string.ascii_lowercase
    if use_upper: chars += string.ascii_uppercase
    if use_digits: chars += string.digits
    if use_special: chars += string.punctuation
    
    if not chars:
        chars = string.ascii_lowercase
        
    return ''.join(random.choice(chars) for _ in range(length))

def generate_dataset(num_samples=10000):
    print(f"Generating a dataset of ~{num_samples} passwords...")
    passwords = []
    
    # 1. Weak passwords (short, lowercase only or digits only or common sequences)
    for _ in range(int(num_samples * 0.3)):
        pw = generate_random_password(random.randint(4, 7), True, False, False, False)
        passwords.append(pw)
    for _ in range(int(num_samples * 0.2)):
        pw = generate_random_password(random.randint(4, 8), False, False, True, False)
        passwords.append(pw)
        
    # 2. Medium passwords (letters + digits, medium length)
    for _ in range(int(num_samples * 0.3)):
        pw = generate_random_password(random.randint(6, 10), True, True, True, False)
        passwords.append(pw)
        
    # 3. Strong passwords (mixed, long)
    for _ in range(int(num_samples * 0.2)):
        pw = generate_random_password(random.randint(10, 16), True, True, True, True)
        passwords.append(pw)
        
    # 4. Predictable/Structured passwords
    structured = [
        'Password123!', '123456', 'qwerty', 'admin123', 'admin', 'Welcome1!', 
        'Letmein123', 'P@ssw0rd', '123123', 'iloveyou', 'sunshine', '111111'
    ]
    passwords.extend(structured * 10)  # Duplicate some common structured ones
    
    data = []
    for count, pw in enumerate(passwords):
        # Determine label using zxcvbn
        # zxcvbn score: 0-4
        score = zxcvbn.zxcvbn(pw)['score']
        
        # Mapping: 0, 1 -> Weak (0), 2 -> Medium (1), 3, 4 -> Strong (2)
        if score <= 1:
            label = 0
        elif score == 2:
            label = 1
        else:
            label = 2
            
        features = extract_features(pw)
        features['password'] = pw
        features['label'] = label
        data.append(features)
        
        if (count + 1) % 2000 == 0:
            print(f"Processed {count + 1} passwords...")
            
    df = pd.DataFrame(data)
    
    # Shuffle the dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Save the dataset
    df.to_csv('labeled_passwords.csv', index=False)
    print(f"Dataset securely generated and saved to 'labeled_passwords.csv' with {len(df)} samples.")
    print("Label distribution:")
    print(df['label'].value_counts())

if __name__ == "__main__":
    generate_dataset()
