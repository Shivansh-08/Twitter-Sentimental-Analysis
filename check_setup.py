#!/usr/bin/env python3
"""
Setup verification script for Real-Time Twitter Sentiment Analysis project.
This script checks if all prerequisites are properly installed and configured.
"""

import sys
import subprocess
import os
from pathlib import Path

def check_command(command, name):
    """Check if a command exists in the system."""
    try:
        subprocess.run([command, '--version'], 
                      capture_output=True, 
                      check=True, 
                      timeout=5)
        print(f"✓ {name} is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        print(f"✗ {name} is NOT installed or not in PATH")
        return False

def check_docker_running():
    """Check if Docker is running."""
    try:
        result = subprocess.run(['docker', 'ps'], 
                              capture_output=True, 
                              check=True, 
                              timeout=5)
        print("✓ Docker is running")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        print("✗ Docker is NOT running or not installed")
        return False

def check_kafka_containers():
    """Check if Kafka containers are running."""
    try:
        result = subprocess.run(['docker', 'ps', '--format', '{{.Names}}'], 
                              capture_output=True, 
                              check=True, 
                              text=True,
                              timeout=5)
        containers = result.stdout.strip().split('\n')
        if 'kafka1' in containers and 'zoo1' in containers:
            print("✓ Kafka and Zookeeper containers are running")
            return True
        else:
            print("⚠ Kafka containers are not running")
            return False
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        print("⚠ Could not check Kafka containers")
        return False

def check_mongodb():
    """Check if MongoDB is accessible."""
    try:
        from pymongo import MongoClient
        client = MongoClient('localhost', 27017, serverSelectionTimeoutMS=2000)
        client.server_info()
        print("✓ MongoDB is running and accessible")
        return True
    except Exception as e:
        print(f"✗ MongoDB is NOT accessible: {e}")
        return False

def check_python_packages():
    """Check if required Python packages are installed."""
    required_packages = [
        'django',
        'pyspark',
        'pymongo',
        'kafka',
        'nltk',
        'pandas',
        'matplotlib',
        'seaborn'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is NOT installed")
            missing.append(package)
    
    return len(missing) == 0, missing

def check_model_files():
    """Check if ML model files exist."""
    base_dir = Path(__file__).parent
    
    model_paths = [
        base_dir / "Kafka-PySpark" / "logistic_regression_model.pkl",
        base_dir / "Django-Dashboard" / "logistic_regression_model.pkl",
    ]
    
    all_exist = True
    for model_path in model_paths:
        if model_path.exists():
            print(f"✓ Model found at: {model_path}")
        else:
            print(f"✗ Model NOT found at: {model_path}")
            all_exist = False
    
    return all_exist

def check_data_files():
    """Check if data files exist."""
    base_dir = Path(__file__).parent
    data_file = base_dir / "Kafka-PySpark" / "twitter_validation.csv"
    
    if data_file.exists():
        print(f"✓ Data file found: {data_file}")
        return True
    else:
        print(f"✗ Data file NOT found: {data_file}")
        return False

def main():
    print("=" * 50)
    print("Real-Time Twitter Sentiment Analysis")
    print("Setup Verification Script")
    print("=" * 50)
    print()
    
    issues = []
    
    print("Checking system prerequisites...")
    print("-" * 50)
    if not check_command('python3', 'Python 3'):
        issues.append("Install Python 3")
    if not check_command('java', 'Java'):
        issues.append("Install Java 8 or 11 (required for PySpark)")
    if not check_docker_running():
        issues.append("Start Docker Desktop")
    print()
    
    print("Checking Docker containers...")
    print("-" * 50)
    if not check_kafka_containers():
        issues.append("Start Kafka containers: docker-compose -f zk-single-kafka-single.yml up -d")
    print()
    
    print("Checking MongoDB...")
    print("-" * 50)
    if not check_mongodb():
        issues.append("Start MongoDB service")
    print()
    
    print("Checking Python packages...")
    print("-" * 50)
    packages_ok, missing = check_python_packages()
    if not packages_ok:
        issues.append(f"Install missing packages: pip install {' '.join(missing)}")
    print()
    
    print("Checking project files...")
    print("-" * 50)
    if not check_model_files():
        issues.append("ML model files are missing")
    if not check_data_files():
        issues.append("Data file (twitter_validation.csv) is missing")
    print()
    
    print("=" * 50)
    if issues:
        print("⚠ Setup Issues Found:")
        for i, issue in enumerate(issues, 1):
            print(f"  {i}. {issue}")
        print()
        print("Please resolve these issues before running the project.")
        print("See SETUP_GUIDE.md for detailed instructions.")
        return 1
    else:
        print("✓ All checks passed! You're ready to run the project.")
        print()
        print("Next steps:")
        print("  1. Run: ./run_project.sh (or follow SETUP_GUIDE.md)")
        print("  2. Start producer, consumer, and Django server in separate terminals")
        return 0

if __name__ == "__main__":
    sys.exit(main())

