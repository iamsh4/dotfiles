#!/usr/bin/env bash
set -e

# Get absolute directory of this script
SCRIPT_DIR=$(dirname "$(readlink -f "$0")")

git_setup() {
    # If user is sh4, then run these commands...
    if [ "$USER" = "sh4" ]; then
        git config --global user.name "sh4"
        git config --global user.email "git@sh4.dev"
    fi

    # Set up git aliases
    git config --global alias.st status
    git config --global alias.c "commit -s"
    git config --global alias.tree "log --graph --oneline --decorate --all"
}

bash_setup() {
    # Remove any line in ~/.bashrc containing "dotfiles-bash.sh"
    sed -i '/dotfiles-bash.sh/d' ~/.bashrc

    # Add the bash.sh file to the ~/.bashrc
    echo "Adding bash.sh to ~/.bashrc"
    echo "source \"$SCRIPT_DIR/dotfiles-bash.sh\"" >> ~/.bashrc
}

install_scripts() {
    # Check if python3-pulsectl is installed
    if ! rpm -q python3-pulsectl > /dev/null; then
        echo "python3-pulsectl is not installed"
        echo "Installing python3-pulsectl"
        sudo dnf install -y python3-pulsectl
    fi

    echo "Installing scripts"
    python3 "$SCRIPT_DIR/bin/install_scripts.py"
}

git_setup
bash_setup
install_scripts