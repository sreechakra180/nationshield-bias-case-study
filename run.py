import os
import sys
import subprocess

def main():
    """
    Run the NATIONSHIELD AI application
    """
    print("Starting NATIONSHIELD AI...")
    
    # Add the project root to the Python path
    project_root = os.path.dirname(os.path.abspath(__file__))
    sys.path.append(project_root)
    
    # Initialize the database if it doesn't exist
    db_path = os.path.join(project_root, "data", "db", "nationshield.db")
    if not os.path.exists(db_path):
        print("Initializing database...")
        init_script = os.path.join(project_root, "src", "data", "init_db.py")
        subprocess.run([sys.executable, init_script])
    
    # Run the Streamlit app
    app_path = os.path.join(project_root, "src", "app.py")
    subprocess.run([
        "streamlit", "run", 
        app_path,
        "--server.port=8501",
        "--server.address=localhost"
    ])

if __name__ == "__main__":
    main()