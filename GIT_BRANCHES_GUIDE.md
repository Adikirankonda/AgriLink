# 🌿 Git Branches Guide - Create & Push Files

This guide explains how to create branches, make changes, and push them to GitHub.

## 📚 Understanding Branches

**Main/Master Branch:** Your primary code branch (production-ready code)
**Feature Branch:** A separate branch for new features or changes
**Why use branches?** Keeps your main code stable while you work on new features

## 🚀 Quick Start: Create & Push a Branch

### Method 1: Create Branch Locally Then Push

```bash
# 1. Make sure you're on main branch and it's up to date
git checkout main
git pull origin main

# 2. Create a new branch
git checkout -b feature/your-feature-name

# Example branch names:
# git checkout -b feature/add-weather-api
# git checkout -b fix/login-bug
# git checkout -b update/schemes-page

# 3. Make your changes to files
# (Edit files in your editor)

# 4. Check what changed
git status

# 5. Add changed files
git add .

# Or add specific files:
# git add index.html
# git add crop.html

# 6. Commit your changes
git commit -m "Add new feature: description of changes"

# 7. Push branch to GitHub (first time)
git push -u origin feature/your-feature-name

# 8. For subsequent pushes on same branch
git push
```

### Method 2: Create Branch on GitHub Then Pull

1. Go to your GitHub repository
2. Click the branch dropdown (usually says "main")
3. Type new branch name: `feature/your-feature-name`
4. Click "Create branch: feature/your-feature-name"
5. Pull the branch locally:
```bash
git fetch origin
git checkout feature/your-feature-name
```

## 📝 Step-by-Step Example

Let's say you want to add a new feature to the crop recommendation page:

```bash
# Step 1: Start from main branch
git checkout main
git pull origin main

# Step 2: Create new branch
git checkout -b feature/add-weather-integration

# Step 3: Make your changes
# (Edit crop.html, add new API calls, etc.)

# Step 4: Check status
git status
# Output shows modified files

# Step 5: Stage changes
git add crop.html
git add static/script.js

# Step 6: Commit
git commit -m "Add weather API integration to crop page"

# Step 7: Push to GitHub
git push -u origin feature/add-weather-integration
```

## 🔄 Common Branch Workflows

### Workflow 1: Feature Development

```bash
# Create feature branch
git checkout -b feature/new-scheme-filter

# Make changes, commit
git add .
git commit -m "Add filter by state for schemes"

# Push to GitHub
git push -u origin feature/new-scheme-filter

# Continue working...
# Make more changes
git add .
git commit -m "Fix filter bug"
git push  # No -u needed after first push
```

### Workflow 2: Bug Fixes

```bash
# Create bug fix branch
git checkout -b fix/market-prices-display

# Fix the bug
# (Edit market.html)

# Commit and push
git add market.html
git commit -m "Fix price display formatting issue"
git push -u origin fix/market-prices-display
```

### Workflow 3: Updates/Improvements

```bash
# Create update branch
git checkout -b update/improve-ui

# Make improvements
# (Update CSS, improve layout)

# Commit and push
git add style.css
git add index.html
git commit -m "Improve UI styling and responsiveness"
git push -u origin update/improve-ui
```

## 📋 Useful Git Commands for Branches

### View Branches
```bash
# List local branches
git branch

# List all branches (local + remote)
git branch -a

# List remote branches only
git branch -r
```

### Switch Between Branches
```bash
# Switch to main branch
git checkout main

# Switch to another branch
git checkout feature/your-branch-name

# Create and switch in one command
git checkout -b new-branch-name
```

### Delete Branches
```bash
# Delete local branch (must be on different branch)
git branch -d branch-name

# Force delete local branch
git branch -D branch-name

# Delete remote branch
git push origin --delete branch-name
```

### Update Branch with Latest Main
```bash
# Switch to your feature branch
git checkout feature/your-branch

# Get latest changes from main
git fetch origin

# Merge main into your branch
git merge origin/main

# Or use rebase (cleaner history)
git rebase origin/main
```

## 🔀 Merging Branches

### Option 1: Merge via GitHub (Recommended)

1. Push your branch to GitHub
2. Go to your repository on GitHub
3. Click "Pull requests" tab
4. Click "New pull request"
5. Select your branch to merge into `main`
6. Review changes
7. Click "Create pull request"
8. Add description and click "Merge pull request"

### Option 2: Merge Locally

```bash
# Switch to main branch
git checkout main

# Pull latest changes
git pull origin main

# Merge your feature branch
git merge feature/your-branch-name

# Push merged changes
git push origin main
```

## 🎯 Branch Naming Conventions

Use clear, descriptive names:

**Good Examples:**
- `feature/add-user-authentication`
- `fix/crop-prediction-error`
- `update/market-prices-api`
- `refactor/backend-code`
- `docs/update-readme`

**Bad Examples:**
- `branch1`
- `test`
- `new-feature`
- `changes`

**Common Prefixes:**
- `feature/` - New features
- `fix/` - Bug fixes
- `update/` - Updates to existing features
- `refactor/` - Code refactoring
- `docs/` - Documentation changes
- `test/` - Testing

## 📤 Pushing Files to Existing Branch

If you're already on a branch and want to push more changes:

```bash
# Check current branch
git branch
# Shows * feature/your-branch (current branch)

# Make changes to files
# (Edit files)

# Add changes
git add .

# Commit
git commit -m "Add more changes"

# Push (no -u needed after first push)
git push
```

## 🔍 Checking Status

```bash
# See what branch you're on
git branch

# See what files changed
git status

# See detailed changes
git diff

# See commit history
git log

# See commits on current branch
git log --oneline
```

## 🆘 Troubleshooting

### Error: "branch already exists"
```bash
# Switch to the existing branch
git checkout existing-branch-name

# Or delete and recreate
git branch -D old-branch-name
git checkout -b new-branch-name
```

### Error: "Your branch is behind"
```bash
# Pull latest changes first
git pull origin main

# Then merge into your branch
git checkout your-branch
git merge main
```

### Error: "Cannot push - diverged branches"
```bash
# Pull and rebase
git pull --rebase origin your-branch-name

# Then push
git push
```

### Undo Last Commit (Keep Changes)
```bash
git reset --soft HEAD~1
```

### Undo Last Commit (Discard Changes)
```bash
git reset --hard HEAD~1
```

## 📚 Complete Workflow Example

Here's a complete example from start to finish:

```bash
# 1. Start fresh on main
git checkout main
git pull origin main

# 2. Create feature branch
git checkout -b feature/add-dark-mode

# 3. Make changes
# Edit style.css, add dark mode styles
# Edit index.html, add toggle button

# 4. Stage changes
git add style.css
git add index.html

# 5. Commit
git commit -m "Add dark mode toggle and styles"

# 6. Push to GitHub
git push -u origin feature/add-dark-mode

# 7. Continue working...
# Add more features
git add static/script.js
git commit -m "Add dark mode JavaScript functionality"
git push

# 8. When done, create Pull Request on GitHub
# Or merge locally:
git checkout main
git merge feature/add-dark-mode
git push origin main
```

## 🎓 Best Practices

1. **Always start from updated main:**
   ```bash
   git checkout main
   git pull origin main
   ```

2. **Create descriptive branch names:**
   - Use prefixes (feature/, fix/, etc.)
   - Be specific about what the branch does

3. **Commit often:**
   - Small, logical commits
   - Clear commit messages

4. **Push regularly:**
   - Don't wait until everything is done
   - Push daily or after major changes

5. **Keep branches focused:**
   - One feature per branch
   - Don't mix unrelated changes

6. **Clean up after merge:**
   ```bash
   # Delete local branch after merging
   git branch -d feature/completed-feature
   
   # Delete remote branch
   git push origin --delete feature/completed-feature
   ```

## 📖 Quick Reference Card

```bash
# Create & switch to branch
git checkout -b branch-name

# Switch branch
git checkout branch-name

# Push branch (first time)
git push -u origin branch-name

# Push branch (subsequent)
git push

# View branches
git branch

# Delete local branch
git branch -d branch-name

# Delete remote branch
git push origin --delete branch-name

# Merge branch into main
git checkout main
git merge branch-name
git push origin main
```

---

**Happy Branching! 🌿**


