#!/usr/bin/env python3
"""
PyPI Upload Script for Jajula Chunking Package

This script handles uploading the package to both TestPyPI and main PyPI
with proper authentication and error handling.
"""

import os
import subprocess
import sys
from pathlib import Path

def check_dist_files():
    """Check if distribution files exist."""
    dist_dir = Path("dist")
    if not dist_dir.exists():
        print("❌ No 'dist' directory found. Please build the package first:")
        print("   python -m build")
        return False
    
    files = list(dist_dir.glob("*"))
    if not files:
        print("❌ No distribution files found in 'dist' directory.")
        print("   Please build the package first: python -m build")
        return False
    
    print(f"✅ Found {len(files)} distribution files:")
    for file in files:
        print(f"   - {file.name}")
    return True

def get_api_token(platform):
    """Get API token from environment variable or prompt user."""
    env_var = f"{platform.upper()}_API_TOKEN"
    token = os.getenv(env_var)
    
    if not token:
        print(f"\n🔑 {platform} API Token Required")
        print(f"Please set the {env_var} environment variable or enter it now:")
        print(f"1. Go to https://{platform}.pypi.org/account/tokens/")
        print("2. Create a new token with 'Entire account' scope")
        print("3. Copy the token (starts with 'pypi-')")
        
        token = input(f"\nEnter your {platform} API token: ").strip()
        
        if not token:
            print("❌ No token provided. Upload cancelled.")
            return None
    
    return token

def upload_to_pypi(platform, token):
    """Upload package to specified PyPI platform."""
    print(f"\n🚀 Uploading to {platform}...")
    
    # Set environment variable for this session
    env_var = f"{platform.upper()}_API_TOKEN"
    os.environ[env_var] = token
    
    # Determine repository URL
    if platform.lower() == "testpypi":
        repo_url = "https://test.pypi.org/legacy/"
        repo_flag = "--repository testpypi"
    else:
        repo_url = "https://upload.pypi.org/legacy/"
        repo_flag = ""
    
    try:
        # Build the twine command
        cmd = f"twine upload {repo_flag} dist/*"
        
        print(f"Executing: {cmd}")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Successfully uploaded to {platform}!")
            print(f"📦 Package available at: https://{platform}.pypi.org/project/jajula-chunking/")
            return True
        else:
            print(f"❌ Upload to {platform} failed:")
            print(f"Error: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error uploading to {platform}: {e}")
        return False

def main():
    """Main upload function."""
    print("🎯 Jajula Chunking - PyPI Upload Script")
    print("=" * 50)
    
    # Check if distribution files exist
    if not check_dist_files():
        sys.exit(1)
    
    # Ask user which platform to upload to
    print("\n📋 Choose upload destination:")
    print("1. TestPyPI (recommended for testing)")
    print("2. Main PyPI (production)")
    print("3. Both (TestPyPI first, then main PyPI)")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        platforms = ["testpypi"]
    elif choice == "2":
        platforms = ["pypi"]
    elif choice == "3":
        platforms = ["testpypi", "pypi"]
    else:
        print("❌ Invalid choice. Please enter 1, 2, or 3.")
        sys.exit(1)
    
    # Upload to selected platforms
    success_count = 0
    
    for platform in platforms:
        print(f"\n{'='*20} {platform.upper()} {'='*20}")
        
        # Get API token
        token = get_api_token(platform)
        if not token:
            continue
        
        # Upload
        if upload_to_pypi(platform, token):
            success_count += 1
        else:
            print(f"⚠️  Skipping remaining platforms due to {platform} failure.")
            break
    
    # Summary
    print(f"\n{'='*50}")
    print("📊 Upload Summary:")
    print(f"✅ Successful uploads: {success_count}/{len(platforms)}")
    
    if success_count == len(platforms):
        print("🎉 All uploads completed successfully!")
        print("\n📦 Your package is now available on PyPI!")
        print("🔗 Install with: pip install jajula-chunking")
    else:
        print("⚠️  Some uploads failed. Check the error messages above.")

if __name__ == "__main__":
    main()


