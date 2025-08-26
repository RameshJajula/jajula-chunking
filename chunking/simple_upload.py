#!/usr/bin/env python3
"""
Simple PyPI Upload Script
Handles authentication and upload more reliably
"""

import os
import subprocess
import sys

def upload_to_pypi(platform="pypi"):
    """Upload package to specified PyPI platform."""
    print(f"🚀 Uploading to {platform.upper()}...")
    
    if platform.lower() == "testpypi":
        cmd = ["twine", "upload", "--repository", "testpypi", "dist/*"]
        repo_name = "TestPyPI"
        repo_url = "https://test.pypi.org/legacy/"
    else:
        cmd = ["twine", "upload", "dist/*"]
        repo_name = "PyPI"
        repo_url = "https://upload.pypi.org/legacy/"
    
    print(f"📦 Repository: {repo_name}")
    print(f"🔗 URL: {repo_url}")
    print(f"💻 Command: {' '.join(cmd)}")
    
    try:
        # Run the upload command
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Successfully uploaded to {repo_name}!")
            print(f"📦 Package available at: https://{platform}.pypi.org/project/jajula-chunking/")
            return True
        else:
            print(f"❌ Upload failed with return code: {result.returncode}")
            print(f"📤 STDOUT: {result.stdout}")
            print(f"❌ STDERR: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error during upload: {e}")
        return False

def main():
    """Main function."""
    print("🎯 Jajula Chunking - Simple PyPI Upload")
    print("=" * 50)
    
    # Check if dist files exist
    if not os.path.exists("dist"):
        print("❌ No 'dist' directory found. Please build first:")
        print("   python -m build")
        return
    
    # List dist files
    dist_files = [f for f in os.listdir("dist") if f.endswith(('.whl', '.tar.gz'))]
    if not dist_files:
        print("❌ No distribution files found. Please build first:")
        print("   python -m build")
        return
    
    print(f"✅ Found {len(dist_files)} distribution files:")
    for file in dist_files:
        print(f"   - {file}")
    
    # Choose platform
    print("\n📋 Choose upload destination:")
    print("1. TestPyPI (testing)")
    print("2. Main PyPI (production)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        platform = "testpypi"
    elif choice == "2":
        platform = "pypi"
    else:
        print("❌ Invalid choice. Using main PyPI.")
        platform = "pypi"
    
    # Upload
    print(f"\n{'='*20} UPLOADING {'='*20}")
    success = upload_to_pypi(platform)
    
    if success:
        print(f"\n🎉 Upload successful!")
        print(f"🔗 Install with: pip install jajula-chunking")
        if platform == "testpypi":
            print(f"🔗 Or from TestPyPI: pip install --index-url https://test.pypi.org/simple/ jajula-chunking")
    else:
        print(f"\n❌ Upload failed. Check the error messages above.")
        print(f"💡 Common solutions:")
        print(f"   - Get a fresh API token from {platform}.pypi.org")
        print(f"   - Ensure token has 'Entire account' scope")
        print(f"   - Check if account email is verified")

if __name__ == "__main__":
    main()


