import os

def create_structure():
    # The root directory is the current folder
    base_dir = "." 
    
    # List of all folders to create
    folders = [
        "config",
        "data/raw",
        "data/processed",
        "data/exports",
        "src/data",
        "src/processing",
        "src/analysis",
        "src/visualization",
        "src/insights",
        "src/utils",
        "dashboard/components",
        "reports/visualizations",
        "reports/insights",
        "notebooks",
        "tests/fixtures",
        "docs",
        "scripts"
    ]
    
    # Loop through the list and create them
    for folder in folders:
        path = os.path.join(base_dir, folder)
        os.makedirs(path, exist_ok=True)
        print(f"Created: {folder}")

    # Create empty __init__.py files so Python treats folders as packages
    init_folders = ["src", "src/data", "src/processing", "src/analysis", "src/visualization", "config"]
    for folder in init_folders:
        init_path = os.path.join(base_dir, folder, "__init__.py")
        with open(init_path, 'w') as f:
            pass # Create an empty file

if __name__ == "__main__":
    create_structure()