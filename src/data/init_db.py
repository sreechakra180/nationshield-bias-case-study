import os
import sqlite3
import pandas as pd
import numpy as np
import random
from pathlib import Path

# Create database directory if it doesn't exist
db_dir = Path('../../data/db')
db_dir.mkdir(parents=True, exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect('../../data/db/nationshield.db')
cursor = conn.cursor()

# Create tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    aadhaar_id TEXT UNIQUE,
    name TEXT,
    dob TEXT,
    address TEXT,
    phone TEXT,
    is_citizen BOOLEAN
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS voice_samples (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    sample_path TEXT,
    embedding TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS face_samples (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    sample_path TEXT,
    embedding TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS watchlist (
    id INTEGER PRIMARY KEY,
    name TEXT,
    nationality TEXT,
    threat_level TEXT,
    face_path TEXT,
    voice_path TEXT,
    face_embedding TEXT,
    voice_embedding TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS threat_logs (
    id INTEGER PRIMARY KEY,
    timestamp TEXT,
    subject_name TEXT,
    aadhaar_id TEXT,
    nationality_voice TEXT,
    nationality_face TEXT,
    threat_score REAL,
    threat_level TEXT,
    watchlist_match BOOLEAN,
    notes TEXT
)
''')

# Create mock data for testing
# Mock Aadhaar IDs (50 Indian citizens)
indian_names = [
    "Aarav Sharma", "Aditi Patel", "Arjun Singh", "Ananya Gupta", "Aryan Kumar",
    "Diya Verma", "Ishaan Malhotra", "Kavya Reddy", "Vihaan Joshi", "Zara Khan",
    "Reyansh Agarwal", "Saanvi Mehta", "Vivaan Choudhury", "Anika Desai", "Advait Nair",
    "Myra Rao", "Dhruv Kapoor", "Ira Iyer", "Kabir Bose", "Kiara Banerjee",
    "Krish Chakraborty", "Mira Saxena", "Neha Mehra", "Ojas Trivedi", "Pari Menon",
    "Rishi Pillai", "Saisha Hegde", "Tanvi Suri", "Udai Ahuja", "Vanya Bhat",
    "Yuvan Chawla", "Zoya Lal", "Arnav Bhatt", "Aisha Kaur", "Ayush Malik",
    "Divya Rajan", "Eshaan Mistry", "Gia Bajaj", "Hridaan Chopra", "Isha Gill",
    "Jivin Khanna", "Kyra Mukherjee", "Laksh Sengupta", "Misha Datta", "Neil Rathore",
    "Prisha Venkatesh", "Rohan Goswami", "Siya Naidu", "Taran Basu", "Ved Chauhan"
]

mock_users = []
for i in range(50):
    aadhaar_id = f"9999{random.randint(1000000, 9999999)}"
    name = indian_names[i]
    dob = f"{random.randint(1960, 2000)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
    address = f"{random.randint(1, 999)}, {random.choice(['Gandhi Road', 'Nehru Street', 'Patel Avenue', 'Singh Lane', 'Kumar Colony'])}, {random.choice(['Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad'])}"
    phone = f"+91{random.randint(7000000000, 9999999999)}"
    mock_users.append((aadhaar_id, name, dob, address, phone, True))

# Insert mock users
cursor.executemany(
    "INSERT OR IGNORE INTO users (aadhaar_id, name, dob, address, phone, is_citizen) VALUES (?, ?, ?, ?, ?, ?)",
    mock_users
)

# Create mock watchlist (10 persons of interest)
watchlist_names = [
    "Abdul Rahman", "Fatima Zaidi", "Chen Wei", "Mohammed Al-Farsi", "Sergei Petrov",
    "Kim Jong-Min", "Ibrahim Qureshi", "Yusuf Al-Bakr", "Zhang Li", "Dmitri Sokolov"
]

watchlist_nationalities = [
    "Pakistani", "Iranian", "Chinese", "Saudi", "Russian",
    "North Korean", "Pakistani", "Syrian", "Chinese", "Russian"
]

watchlist_threat_levels = [
    "High", "Medium", "High", "Medium", "High",
    "High", "Medium", "High", "Medium", "Medium"
]

mock_watchlist = []
for i in range(10):
    name = watchlist_names[i]
    nationality = watchlist_nationalities[i]
    threat_level = watchlist_threat_levels[i]
    face_path = f"../../data/mock/watchlist/face_{i+1}.jpg"
    voice_path = f"../../data/mock/watchlist/voice_{i+1}.wav"
    # Placeholder for embeddings (would be actual vectors in real implementation)
    face_embedding = str(np.random.rand(128).tolist())
    voice_embedding = str(np.random.rand(128).tolist())
    mock_watchlist.append((name, nationality, threat_level, face_path, voice_path, face_embedding, voice_embedding))

# Insert mock watchlist
cursor.executemany(
    "INSERT OR IGNORE INTO watchlist (name, nationality, threat_level, face_path, voice_path, face_embedding, voice_embedding) VALUES (?, ?, ?, ?, ?, ?, ?)",
    mock_watchlist
)

# Save watchlist as CSV for easy import
watchlist_df = pd.DataFrame({
    'name': watchlist_names,
    'nationality': watchlist_nationalities,
    'threat_level': watchlist_threat_levels,
    'face_path': [f"../../data/mock/watchlist/face_{i+1}.jpg" for i in range(10)],
    'voice_path': [f"../../data/mock/watchlist/voice_{i+1}.wav" for i in range(10)]
})
os.makedirs('../../data/mock/watchlist', exist_ok=True)
watchlist_df.to_csv('../../data/mock/watchlist/watchlist.csv', index=False)

# Commit changes and close connection
conn.commit()
conn.close()

print("Database initialized with mock data successfully!")