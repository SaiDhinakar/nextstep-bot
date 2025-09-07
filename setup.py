#!/usr/bin/env python3
"""
NextStep Bot Setup Script
Automatically sets up the environment, dependencies, and API keys
"""

import os
import sys
import subprocess
import shutil
import webbrowser
from pathlib import Path

class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_colored(text, color=Colors.ENDC):
    """Print colored text to terminal"""
    print(f"{color}{text}{Colors.ENDC}")

def print_banner():
    """Print setup banner"""
    print_colored("=" * 60, Colors.HEADER)
    print_colored("    NextStep Bot - Automated Setup Script", Colors.HEADER + Colors.BOLD)
    print_colored("=" * 60, Colors.HEADER)
    print()

def check_python_version():
    """Check if Python version is compatible"""
    python_version = sys.version_info
    if python_version.major != 3 or python_version.minor < 10:
        print_colored("❌ Error: Python 3.10 or higher is required!", Colors.FAIL)
        print_colored(f"Current version: {python_version.major}.{python_version.minor}", Colors.WARNING)
        sys.exit(1)
    print_colored(f"✅ Python {python_version.major}.{python_version.minor} detected", Colors.OKGREEN)

def check_uv_installed():
    """Check if uv is installed, install if not"""
    try:
        subprocess.run(["uv", "--version"], check=True, capture_output=True)
        print_colored("✅ uv package manager found", Colors.OKGREEN)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print_colored("📦 Installing uv package manager...", Colors.OKBLUE)
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", "uv"], check=True)
            print_colored("✅ uv installed successfully", Colors.OKGREEN)
            return True
        except subprocess.CalledProcessError:
            print_colored("❌ Failed to install uv", Colors.FAIL)
            return False

def setup_virtual_environment():
    """Create and setup virtual environment"""
    venv_path = Path(".venv")
    
    if venv_path.exists():
        print_colored("✅ Virtual environment already exists", Colors.OKGREEN)
        return True
    
    print_colored("🔧 Creating virtual environment...", Colors.OKBLUE)
    try:
        subprocess.run(["uv", "venv", ".venv"], check=True)
        print_colored("✅ Virtual environment created", Colors.OKGREEN)
        return True
    except subprocess.CalledProcessError:
        print_colored("❌ Failed to create virtual environment", Colors.FAIL)
        return False

def install_dependencies():
    """Install project dependencies"""
    print_colored("📚 Installing dependencies...", Colors.OKBLUE)
    try:
        subprocess.run(["uv", "sync"], check=True)
        print_colored("✅ Dependencies installed successfully", Colors.OKGREEN)
        return True
    except subprocess.CalledProcessError:
        print_colored("❌ Failed to install dependencies", Colors.FAIL)
        return False

def get_gemini_api_key():
    """Guide user to get Gemini API key"""
    print_colored("\n🔑 Gemini API Key Setup", Colors.HEADER + Colors.BOLD)
    print_colored("-" * 30, Colors.HEADER)
    
    print_colored("\nTo use this bot, you need a Gemini API key from Google AI.", Colors.OKBLUE)
    print_colored("This is FREE and takes just a few minutes to set up!", Colors.OKGREEN)
    
    print_colored("\n📖 Follow these steps:", Colors.OKBLUE)
    print_colored("1. Visit: https://ai.google.dev/gemini-api/docs/api-key", Colors.OKCYAN)
    print_colored("2. Click 'Get API Key' or 'Create API Key'", Colors.OKCYAN)
    print_colored("3. Sign in with your Google account", Colors.OKCYAN)
    print_colored("4. Create a new API key", Colors.OKCYAN)
    print_colored("5. Copy the generated API key", Colors.OKCYAN)
    
    # Ask if user wants to open the URL
    while True:
        open_browser = input(f"\n{Colors.OKBLUE}Would you like me to open the API key page in your browser? (y/n): {Colors.ENDC}").strip().lower()
        if open_browser in ['y', 'yes']:
            try:
                webbrowser.open("https://ai.google.dev/gemini-api/docs/api-key")
                print_colored("🌐 Opening browser...", Colors.OKGREEN)
                break
            except Exception:
                print_colored("❌ Could not open browser. Please visit the URL manually.", Colors.WARNING)
                break
        elif open_browser in ['n', 'no']:
            print_colored("Please visit the URL manually: https://ai.google.dev/gemini-api/docs/api-key", Colors.OKCYAN)
            break
        else:
            print_colored("Please enter 'y' or 'n'", Colors.WARNING)
    
    # Get API key from user
    while True:
        api_key = input(f"\n{Colors.OKBLUE}Please paste your Gemini API key here: {Colors.ENDC}").strip()
        if api_key and len(api_key) > 20:  # Basic validation
            return api_key
        else:
            print_colored("❌ Invalid API key. Please make sure you copied the complete key.", Colors.FAIL)

def setup_env_file():
    """Setup .env file with API key"""
    web_dir = Path("web")
    env_file = web_dir / ".env"
    env_example = web_dir / ".env.example"
    
    # Create web directory if it doesn't exist
    web_dir.mkdir(exist_ok=True)
    
    # Check if .env already exists and has API key
    if env_file.exists():
        with open(env_file, 'r') as f:
            content = f.read()
            if "GEMINI_API_KEY=" in content and "your_gemini_api_key_here" not in content:
                print_colored("✅ .env file already configured with API key", Colors.OKGREEN)
                return True
    
    print_colored("🔧 Setting up .env file...", Colors.OKBLUE)
    
    # Copy from example if it exists, otherwise create basic template
    if env_example.exists():
        shutil.copy(env_example, env_file)
    else:
        # Create basic .env template
        env_content = """# NextStep Career Guidance Bot Environment Configuration

# Gemini AI API Key (Required for advanced AI responses)
# Get your API key from: https://ai.google.dev/gemini-api/docs/api-key
GEMINI_API_KEY=your_gemini_api_key_here

# Flask Configuration
FLASK_SECRET_KEY=your_secret_key_here
FLASK_DEBUG=True

# RAG System Configuration
VECTOR_DB_PATH=./vectordb
FEEDBACK_STORAGE_PATH=./chat_data/feedback_data.json

# Web Search Configuration
WEB_SEARCH_ENABLED=True
MAX_WEB_RESULTS=3

# Logging Configuration
LOG_LEVEL=INFO
"""
        with open(env_file, 'w') as f:
            f.write(env_content)
    
    # Get API key from user
    api_key = get_gemini_api_key()
    
    # Update .env file with the API key
    with open(env_file, 'r') as f:
        content = f.read()
    
    # Replace the placeholder API key
    content = content.replace("your_gemini_api_key_here", api_key)
    content = content.replace("GEMINI_API_KEY=", f"GEMINI_API_KEY={api_key}")
    
    # Generate a random Flask secret key
    import secrets
    flask_secret = secrets.token_hex(32)
    content = content.replace("your_secret_key_here", flask_secret)
    
    with open(env_file, 'w') as f:
        f.write(content)
    
    print_colored("✅ .env file configured successfully", Colors.OKGREEN)
    print_colored(f"📁 Configuration saved to: {env_file.absolute()}", Colors.OKCYAN)
    return True

def verify_setup():
    """Verify the setup is complete"""
    print_colored("\n🔍 Verifying setup...", Colors.OKBLUE)
    
    checks = [
        (Path(".venv").exists(), "Virtual environment"),
        (Path("pyproject.toml").exists(), "Project configuration"),
        (Path("web/.env").exists(), "Environment file"),
    ]
    
    all_good = True
    for check, description in checks:
        if check:
            print_colored(f"✅ {description}", Colors.OKGREEN)
        else:
            print_colored(f"❌ {description}", Colors.FAIL)
            all_good = False
    
    return all_good

def print_next_steps():
    """Print instructions for next steps"""
    print_colored("\n🎉 Setup Complete!", Colors.OKGREEN + Colors.BOLD)
    print_colored("=" * 40, Colors.OKGREEN)
    
    print_colored("\n📋 Next Steps:", Colors.OKBLUE + Colors.BOLD)
    print_colored("1. Activate the virtual environment:", Colors.OKCYAN)
    print_colored("   source .venv/bin/activate", Colors.ENDC)
    
    print_colored("\n2. Run the web application:", Colors.OKCYAN)
    print_colored("   cd web && uv run python app.py", Colors.ENDC)
    
    print_colored("\n3. Open your browser to:", Colors.OKCYAN)
    print_colored("   http://localhost:5000", Colors.ENDC)
    
    print_colored("\n📚 Additional Commands:", Colors.OKBLUE + Colors.BOLD)
    print_colored("• Update dependencies: uv sync", Colors.OKCYAN)
    
    print_colored(f"\n💡 Your API key is stored in: {Path('web/.env').absolute()}", Colors.WARNING)
    print_colored("Keep this file secure and never commit it to version control!", Colors.WARNING)

def main():
    """Main setup function"""
    try:
        print_banner()
        
        # Step 1: Check Python version
        check_python_version()
        
        # Step 2: Check/install uv
        if not check_uv_installed():
            sys.exit(1)
        
        # Step 3: Setup virtual environment
        if not setup_virtual_environment():
            sys.exit(1)
        
        # Step 4: Install dependencies
        if not install_dependencies():
            sys.exit(1)
        
        # Step 5: Setup .env file with API key
        if not setup_env_file():
            sys.exit(1)
        
        # Step 6: Verify setup
        if not verify_setup():
            print_colored("\n❌ Setup verification failed. Please check the errors above.", Colors.FAIL)
            sys.exit(1)
        
        # Step 7: Print next steps
        print_next_steps()
        
    except KeyboardInterrupt:
        print_colored("\n\n⚠️  Setup interrupted by user.", Colors.WARNING)
        sys.exit(1)
    except Exception as e:
        print_colored(f"\n❌ Unexpected error: {e}", Colors.FAIL)
        sys.exit(1)

if __name__ == "__main__":
    main()
