#!bin/bash
# Remove local git history
echo "Remove local git history"
rm -rf .git

# Initialise project
echo "Initialise git project"
git init
git branch -M main
git config --global user.name "StathZa"
git config --global user.email "142407371+StathZa@users.noreply.github.com"

# create a  dedicated gitignore file
echo "Creating .gitignore file"
cat > .gitignore << 'EOF'
# Python-generated files
__pycache__/
*.py[oc]
build/
dist/
wheels/
*.egg-info
old/

# Virtual environments
.venv

# Secrets
dev.env
.env
.env.*
*.pem
*.key

# Python / uv
.venv/
__pycache__/
*.py[cod]
*.egg-info/
.pytest_cache/
.ruff_cache/

# Jupyter
.ipynb_checkpoints/
*.nbconvert.ipynb

# Logs / local outputs
logs/
*.log
output/

# OS / editor
.DS_Store
.vscode/
.idea/
*.swp
EOF

# commit changes
echo "Commiting local changes on git server"
git add .
git commit -m "Initial BTS measurements project commit"