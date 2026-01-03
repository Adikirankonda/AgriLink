# ⚡ Quick Reference: Branch Commands

## 🚀 Most Common Workflow

```bash
# 1. Create new branch
git checkout -b feature/your-feature-name

# 2. Make changes (edit files)

# 3. Add and commit
git add .
git commit -m "Your commit message"

# 4. Push to GitHub
git push -u origin feature/your-feature-name
```

## 📋 Essential Commands

### Create Branch
```bash
git checkout -b branch-name
```

### Switch Branch
```bash
git checkout branch-name
```

### Push Branch (First Time)
```bash
git push -u origin branch-name
```

### Push Branch (After First Time)
```bash
git push
```

### View Branches
```bash
git branch
```

### Delete Local Branch
```bash
git branch -d branch-name
```

### Delete Remote Branch
```bash
git push origin --delete branch-name
```

## 🔄 Complete Example

```bash
# Start from main
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/add-search

# Make changes
# (Edit your files)

# Commit
git add .
git commit -m "Add search functionality"

# Push
git push -u origin feature/add-search
```

## 🎯 Branch Name Examples

```bash
git checkout -b feature/add-weather-api
git checkout -b fix/login-error
git checkout -b update/market-prices
git checkout -b docs/update-readme
```

---

**See GIT_BRANCHES_GUIDE.md for detailed explanations!**


