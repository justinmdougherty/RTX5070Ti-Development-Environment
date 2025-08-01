# Multiple GitHub Account Management Guide

## 🔀 **Method 1: GitHub CLI Account Switching (Recommended)**

GitHub CLI v2.76.2 supports multiple account management with `gh auth switch`.

### **Step 1: Login to Your First Account**
```bash
# Login to your first account (e.g., personal)
gh auth login
# Follow prompts:
# - Select GitHub.com
# - Choose HTTPS or SSH
# - Authenticate via web browser or token
```

### **Step 2: Login to Your Second Account**
```bash
# Add a second account
gh auth login --hostname github.com
# This will add another account while keeping the first one
```

### **Step 3: Switch Between Accounts**
```bash
# List all authenticated accounts
gh auth status

# Switch to a specific account
gh auth switch --user username1
gh auth switch --user username2

# Or switch by selecting from a list
gh auth switch
```

### **Step 4: Verify Current Account**
```bash
# Check which account is currently active
gh api user

# Quick status check
gh auth status
```

## 🔧 **Method 2: SSH Key Management (Advanced)**

For more granular control, use different SSH keys for different accounts.

### **Step 1: Generate SSH Keys for Each Account**
```bash
# Personal account key
ssh-keygen -t rsa -b 4096 -C "personal@example.com" -f ~/.ssh/id_rsa_personal

# Work account key  
ssh-keygen -t rsa -b 4096 -C "work@company.com" -f ~/.ssh/id_rsa_work
```

### **Step 2: Add SSH Keys to GitHub**
```bash
# Copy public keys to clipboard
clip < ~/.ssh/id_rsa_personal.pub
clip < ~/.ssh/id_rsa_work.pub

# Add each public key to the respective GitHub account:
# GitHub → Settings → SSH and GPG keys → New SSH key
```

### **Step 3: Configure SSH Config**
Create/edit `~/.ssh/config`:
```bash
# Personal GitHub
Host github-personal
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_rsa_personal
  IdentitiesOnly yes

# Work GitHub
Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_rsa_work
  IdentitiesOnly yes
```

### **Step 4: Clone Repositories with Different Hosts**
```bash
# Personal repos
git clone git@github-personal:username/repo.git

# Work repos
git clone git@github-work:company/repo.git
```

## 📁 **Method 3: Directory-Based Git Configuration**

Set up different Git configurations for different project directories.

### **Step 1: Create Directory Structure**
```bash
mkdir -p ~/Development/Personal
mkdir -p ~/Development/Work
```

### **Step 2: Global Git Config**
```bash
# Set up conditional includes in ~/.gitconfig
git config --global includeIf.gitdir:~/Development/Personal/.path ~/.gitconfig-personal
git config --global includeIf.gitdir:~/Development/Work/.path ~/.gitconfig-work
```

### **Step 3: Create Account-Specific Configs**

**~/.gitconfig-personal:**
```ini
[user]
    name = Your Personal Name
    email = personal@example.com
[github]
    user = personal-username
```

**~/.gitconfig-work:**
```ini
[user]
    name = Your Work Name
    email = work@company.com
[github]
    user = work-username
```

## 🚀 **Method 4: GitHub CLI Profiles (Recommended for Simplicity)**

### **Quick Account Switching Commands**
```bash
# Create aliases for quick switching
gh alias set switch-personal 'auth switch --user personal-username'
gh alias set switch-work 'auth switch --user work-username'

# Now you can quickly switch:
gh switch-personal
gh switch-work
```

## 📋 **Best Practices**

### **1. Environment Variables**
```bash
# Add to your shell profile (.bashrc, .zshrc, etc.)
export GITHUB_USER_PERSONAL="personal-username"
export GITHUB_USER_WORK="work-username"

# Quick functions
function gh-personal() {
    gh auth switch --user $GITHUB_USER_PERSONAL
    echo "Switched to personal GitHub account"
}

function gh-work() {
    gh auth switch --user $GITHUB_USER_WORK
    echo "Switched to work GitHub account"
}
```

### **2. Visual Indicators**
```bash
# Add to your prompt to show current GitHub user
function git_prompt_info() {
    if command -v gh >/dev/null 2>&1; then
        local user=$(gh api user --jq '.login' 2>/dev/null)
        if [ -n "$user" ]; then
            echo " [$user]"
        fi
    fi
}

# Add to your PS1 prompt
PS1="$PS1\$(git_prompt_info) $ "
```

### **3. Project-Specific Setup**
```bash
# When starting a new project, set the correct account
cd new-project
gh auth switch --user appropriate-username
git config user.email "appropriate@email.com"
git config user.name "Appropriate Name"
```

## ⚡ **Quick Start Recommendation**

For your development setup, I recommend **Method 1 (GitHub CLI switching)** because:

1. ✅ **Simple**: Just use `gh auth switch`
2. ✅ **Integrated**: Works seamlessly with GitHub CLI
3. ✅ **Visual**: Easy to check current account with `gh auth status`
4. ✅ **Fast**: Quick switching between accounts

## 🎯 **Next Steps**

1. **Login to your first account**: `gh auth login`
2. **Add your second account**: `gh auth login --hostname github.com`
3. **Test switching**: `gh auth switch`
4. **Set up aliases**: Create quick-switch commands
5. **Configure your development directories** with appropriate account settings

Would you like me to help you set up any of these methods?
