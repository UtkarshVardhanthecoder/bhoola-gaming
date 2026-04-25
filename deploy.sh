#!/bin/bash

# Bhoola Gaming - Deployment Script
# Usage: ./deploy.sh

set -e

PROJECT_DIR="/Users/utkarshvardhan/projects/bhoolagaming"
cd "$PROJECT_DIR"

echo "=========================================="
echo "  BHOOLA GAMING - DEPLOYMENT SCRIPT"
echo "=========================================="
echo ""

# Check if git repo exists
if [ ! -d ".git" ]; then
    echo "[1/6] Initializing Git repository..."
    git init
else
    echo "[1/6] Git repository already initialized"
fi

# Check git remote
echo "[2/6] Checking Git remote..."
if ! git remote -v | grep -q origin; then
    echo "Please add your GitHub repo:"
    echo "  git remote add origin https://github.com/YOUR_USERNAME/bhoola-gaming.git"
    echo ""
    echo "Or run manually:"
    echo "  gh repo create bhoola-gaming --public --source=. --push"
    exit 1
fi

# Show changes
echo "[3/6] Checking changes..."
git status --short

# Commit
echo "[4/6] Committing changes..."
git add -A
git commit -m "Update games - Stake.com mechanics" || echo "No changes to commit"

# Push to GitHub
echo "[5/6] Pushing to GitHub..."
git push -u origin main || {
    echo ""
    echo "ERROR: Failed to push to GitHub"
    echo ""
    echo "Please either:"
    echo "1. Login to GitHub CLI: gh auth login"
    echo "2. Or push manually: git push -u origin main"
    exit 1
}

echo "[6/6] Deployment complete!"
echo ""
echo "Next steps:"
echo "1. Go to vercel.com/new"
echo "2. Import your bhoola-gaming repo"
echo "3. Vercel will auto-detect Flask settings"
echo "4. Deploy!"
echo ""
echo "Or use Vercel CLI:"
echo "  cd $PROJECT_DIR"
echo "  vercel --prod"