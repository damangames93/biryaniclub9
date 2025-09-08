
import zipfile
import os
from datetime import datetime

def create_deployment_zip():
    """Create a deployment-ready zip file for Render"""
    
    # Files and directories to include
    include_files = [
        'app.py',
        'main.py', 
        'models.py',
        'routes.py',
        'utils.py',
        'requirements.txt',
        'render.yaml',
        'setup.py'
    ]
    
    include_dirs = [
        'templates',
        'static'
    ]
    
    # Create zip filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    zip_filename = f"biryani_club_deployment_{timestamp}.zip"
    
    print(f"Creating deployment zip: {zip_filename}")
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Add individual files
        for file in include_files:
            if os.path.exists(file):
                zipf.write(file)
                print(f"Added: {file}")
        
        # Add directories
        for dir_name in include_dirs:
            if os.path.exists(dir_name):
                for root, dirs, files in os.walk(dir_name):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(file_path)
                        zipf.write(file_path, arcname)
                        print(f"Added: {arcname}")
    
    print(f"\n✅ Deployment zip created: {zip_filename}")
    print(f"📁 File size: {os.path.getsize(zip_filename) / 1024 / 1024:.2f} MB")
    
    print("\n🚀 Ready for Render deployment!")
    print("📋 Instructions:")
    print("1. Upload the zip file to your Git repository")
    print("2. Connect your repo to Render")
    print("3. Render will use the render.yaml configuration")
    print("4. Your app will be live!")
    
    return zip_filename

if __name__ == "__main__":
    create_deployment_zip()
