# ⚡ Quick Start: Deploy to GitHub

## Prerequisites
- Git installed: https://git-scm.com/downloads
- GitHub account: https://github.com/signup

## 5-Minute Setup

### 1. Create GitHub Repository
1. Go to https://github.com/new
2. Name: `krishimitra`
3. Click "Create repository"

### 2. Open Terminal in Project Folder
```bash
cd C:\Users\24pa1\Desktop\agrilink-html-css
```

### 3. Run These Commands

```bash
# Initialize Git
git init

# Configure Git (first time only)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Add all files
git add .

# Commit
git commit -m "Initial commit: KrishiMitra project"

# Connect to GitHub (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/krishimitra.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 4. Enter GitHub Credentials
- Username: Your GitHub username
- Password: Use a Personal Access Token (not your password)
  - Get token: GitHub → Settings → Developer settings → Personal access tokens

## ✅ Done!

Your code is now on GitHub at:
`https://github.com/YOUR_USERNAME/krishimitra`

## 🔄 Update Later

When you make changes:
```bash
git add .
git commit -m "Description of changes"
git push
```

## 📖 Full Guide

See [GITHUB_DEPLOYMENT.md](GITHUB_DEPLOYMENT.md) for detailed instructions.

