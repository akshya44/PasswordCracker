import math
import re

def shannon_entropy(password):
    """
    Computes Shannon's entropy based on character frequency in the string.
    H = - sum(p * log2(p))
    """
    if not password:
        return 0.0
    entropy = 0.0
    for char in set(password):
        p = password.count(char) / len(password)
        entropy -= p * math.log2(p)
    return entropy

def password_space_entropy(password):
    """
    Computes theoretical password space entropy.
    H = L * log2(N)
    L = length
    N = pool size (lowercase, uppercase, digits, symbols)
    """
    if not password:
        return 0.0
    pool_size = 0
    if re.search(r'[a-z]', password):
        pool_size += 26
    if re.search(r'[A-Z]', password):
        pool_size += 26
    if re.search(r'\d', password):
        pool_size += 10
    if re.search(r'[^a-zA-Z\d]', password):
        pool_size += 32
    
    if pool_size == 0:
        return 0.0
        
    return len(password) * math.log2(pool_size)

def extract_features(password):
    """
    Extracts structural and behavioural features from a password.
    Returns a dictionary of features.
    """
    features = {}
    password = str(password) if password is not None else ""
    length = len(password)
    features['length'] = length
    
    features['num_lowercase'] = len(re.findall(r'[a-z]', password))
    features['num_uppercase'] = len(re.findall(r'[A-Z]', password))
    features['num_digits'] = len(re.findall(r'\d', password))
    features['num_specials'] = len(re.findall(r'[^a-zA-Z\d]', password))
    
    features['shannon_entropy'] = shannon_entropy(password)
    features['space_entropy'] = password_space_entropy(password)
    
    # Repetition sequence count (e.g., 'aa', '111')
    repetition_count = 0
    for i in range(1, length):
        if password[i] == password[i-1]:
            repetition_count += 1
    features['repetition_count'] = repetition_count
    
    # Sequential patterns (e.g., '123', 'abc', 'qwe')
    sequences = ['123', '234', '345', '456', '567', '689', '890', '098', '987', '876', '765', '654', '543', '432', '321',
                 'abc', 'bcd', 'cde', 'def', 'efg', 'fgh', 'ghi', 'hij', 'ijk', 'jkl', 'klm', 'lmn', 'mno', 'nop', 'opq', 'pqr', 'qrs', 'rst', 'stu', 'tuv', 'uvw', 'vwx', 'wxy', 'xyz',
                 'qwerty', 'asdf', 'zxcv', 'qwe', 'asd', 'zxc']
    seq_count = 0
    lower_pass = password.lower()
    for seq in sequences:
        if seq in lower_pass:
            seq_count += 1
    features['sequential_count'] = seq_count
    
    # Unique characters count
    features['unique_chars'] = len(set(password))
    
    return features
