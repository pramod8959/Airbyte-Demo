#!/bin/bash#!/bin/bash



# GitHub Setup Script for Airbyte Demo# GitHub Setup Script for Airbyte Demo

# Run this script after installing Xcode command line tools# Run this script after installing Xcode command line tools



echo "🚀 Setting up GitHub repository for Airbyte Demo..."echo "🚀 Setting up GitHub repository for Airbyte Demo..."

echo "=================================================="echo "=================================================="



# Check if git is available# Check if git is available

if ! command -v git &> /dev/null; thenif ! command -v git &> /dev/null; then

    echo "❌ Git is not available. Please install Xcode command line tools first:"    echo "❌ Git is not available. Please install Xcode command line tools first:"

    echo "   xcode-select --install"    echo "   xcode-select --install"

    exit 1    exit 1

fifi



# Initialize git repository# Initialize git repository

echo "📁 Initializing git repository..."echo "📁 Initializing git repository..."

git initgit init



# Configure git user (update with your details)# Configure git user (update with your details)

echo "👤 Configuring git user..."echo "👤 Configuring git user..."

git config user.name "Pramod Dewangan" git config user.name "Pramod Dewangan"

git config user.email "pramod8959@gmail.com"git config user.email "pramod8959@gmail.com"



# Add all files to staging# Create .gitignore file

echo "📦 Adding files to git..."echo "📝 Creating .gitignore..."

git add .cat > .gitignore << EOF

# Python

# Create initial commit__pycache__/

echo "💾 Creating initial commit..."*.py[cod]

git commit -m "🎉 Initial commit: Complete Airbyte Demo with ETL Pipeline"*$py.class

*.so

# Add remote repository.Python

echo "🔗 Adding remote repository..."env/

git remote add origin https://github.com/pramod8959/Airbyte-Demo.gitvenv/

ENV/

# Instructions for authentication*.egg-info/

echo "🔐 To push to GitHub:"

echo "   1. Generate a personal access token at: https://github.com/settings/tokens"# Docker

echo "   2. Run: git remote set-url origin https://YOUR_TOKEN@github.com/pramod8959/Airbyte-Demo.git".docker/

echo "   3. Run: git push -u origin main"

# IDE

echo "==================================================".vscode/

echo "✅ Repository setup complete!".idea/

echo "🎉 Your data integration project is ready for GitHub!"*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Environment variables
.env
.env.local

# Database
*.db
*.sqlite

# Temporary files
tmp/
temp/
EOF

# Add all files to staging
echo "📦 Adding files to git..."
git add .

# Create initial commit
echo "💾 Creating initial commit..."
git commit -m "🎉 Initial commit: Complete Airbyte Demo with ETL Pipeline

Features:
- ✅ JSON API server (Node.js)
- ✅ MySQL database with Docker
- ✅ Python ETL pipeline
- ✅ Adminer database interface
- ✅ Docker Compose orchestration
- ✅ Complete documentation
- ✅ Real-world data integration demo

This project demonstrates modern data engineering concepts
and provides a foundation for production Airbyte integration."

# Add remote repository
echo "🔗 Adding remote repository..."
git remote add origin https://github.com/pramod8959/Airbyte-Demo.git

# Set up authentication with token
echo "🔐 Setting up authentication..."
git remote set-url origin https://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@github.com/pramod8959/Airbyte-Demo.git

# Create main branch and push
echo "🚀 Pushing to GitHub..."
git branch -M main
git push -u origin main

echo "=================================================="
echo "✅ SUCCESS! Your Airbyte Demo is now on GitHub!"
echo ""
echo "🔗 Repository URL: https://github.com/pramod8959/Airbyte-Demo"
echo ""
echo "📋 What was uploaded:"
echo "   ✅ README.md - Main documentation"
echo "   ✅ PROJECT_SUMMARY.md - Detailed analysis"
echo "   ✅ docker-compose.yml - Container setup"
echo "   ✅ server.js - JSON API server"
echo "   ✅ etl_pipeline.py - ETL automation"
echo "   ✅ requirements.txt - Python dependencies"
echo "   ✅ dummy_data/ - Sample data"
echo "   ✅ .gitignore - Git ignore rules"
echo ""
echo "🔒 Security Reminder:"
echo "   Please regenerate your GitHub token for security!"
echo ""
echo "🎉 Your data integration project is now live on GitHub!"
EOF