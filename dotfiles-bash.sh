# To be included in .bashrc

vvv() {
    if [ -d ".venv" ]; then
        echo "✅ Found .venv! Activating..."
        source .venv/bin/activate
    elif [ -d "venv" ]; then
        echo "✅ Found venv! Activating..."
        source venv/bin/activate
    else
        echo "❌ Error: Neither .venv nor venv found in this directory."
        return 1
    fi
}
