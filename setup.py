#!/usr/bin/env python
"""
Quick setup script for გარდასახვა Rugby Website
Automates the initial setup process
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(text):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"⏳ {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Done!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        print(f"Output: {e.output}")
        return False

def main():
    print_header("გარდასახვა Rugby Website - Setup Script")

    print("This script will:")
    print("  1. Check Python installation")
    print("  2. Install required packages")
    print("  3. Setup database")
    print("  4. Create media directories")
    print("  5. Generate SECRET_KEY")
    print("\n")

    response = input("Continue? (y/n): ")
    if response.lower() != 'y':
        print("Setup cancelled.")
        sys.exit(0)

    # Check Python version
    print_header("Step 1: Checking Python Version")
    python_version = sys.version_info
    print(f"Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    print("✅ Python version is compatible")

    # Install requirements
    print_header("Step 2: Installing Requirements")
    if not run_command("pip install -r requirements.txt", "Installing packages"):
        print("⚠️  Package installation failed. Please run manually:")
        print("    pip install -r requirements.txt")

    # Create directories
    print_header("Step 3: Creating Directories")
    dirs = ['media', 'staticfiles', 'media/players', 'media/news', 'media/gallery', 'media/sponsors']
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created: {dir_path}")

    # Generate SECRET_KEY
    print_header("Step 4: Generating SECRET_KEY")
    try:
        from django.core.management.utils import get_random_secret_key
        secret_key = get_random_secret_key()
        print(f"\n🔑 Your SECRET_KEY:\n{secret_key}\n")
        print("⚠️  IMPORTANT: Save this SECRET_KEY!")
        print("   Copy it to your .env file or environment variables")

        # Create .env if it doesn't exist
        if not os.path.exists('.env'):
            with open('.env', 'w') as f:
                f.write(f"SECRET_KEY={secret_key}\n")
                f.write("DEBUG=True\n")
                f.write("ALLOWED_HOSTS=localhost,127.0.0.1\n")
            print("✅ Created .env file with SECRET_KEY")
    except ImportError:
        print("⚠️  Django not installed yet. Install packages first.")

    # Run migrations
    print_header("Step 5: Setting Up Database")
    if not run_command("python manage.py migrate", "Running migrations"):
        print("⚠️  Database setup failed. Please run manually:")
        print("    python manage.py migrate")

    # Collect static files
    print_header("Step 6: Collecting Static Files")
    if not run_command("python manage.py collectstatic --no-input", "Collecting static files"):
        print("⚠️  Static files collection failed. You can run this later:")
        print("    python manage.py collectstatic")

    # Final instructions
    print_header("Setup Complete! 🎉")
    print("Next steps:")
    print("\n1. Create admin user:")
    print("   python manage.py createsuperuser")
    print("\n2. Start development server:")
    print("   python manage.py runserver")
    print("\n3. Open in browser:")
    print("   http://127.0.0.1:8000/")
    print("   http://127.0.0.1:8000/admin/")
    print("\n4. See QUICKSTART.md for detailed instructions")
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
