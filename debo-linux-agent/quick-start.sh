#!/bin/bash

# Debo Quick Start Script
# Sets up and launches Debo - The King of Penguins

set -e

# Colors
CYAN='\033[96m'
GREEN='\033[92m'
YELLOW='\033[93m'
RED='\033[91m'
BOLD='\033[1m'
END='\033[0m'

echo -e "${CYAN}${BOLD}"
cat << "EOF"
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              🐧 DEBO - THE KING OF PENGUINS 🐧           ║
║                  Quick Start Setup                        ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
EOF
echo -e "${END}"

# Check Python version
echo -e "${CYAN}Checking Python version...${END}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 is not installed!${END}"
    echo -e "${YELLOW}Please install Python 3.8 or higher${END}"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo -e "${GREEN}✓ Python ${PYTHON_VERSION} found${END}"

# Check minimum version (3.8)
if python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)'; then
    echo -e "${GREEN}✓ Python version is compatible${END}"
else
    echo -e "${RED}Python 3.8 or higher is required${END}"
    exit 1
fi

# Create scripts directory
mkdir -p scripts
touch scripts/.gitkeep

# Make main.py executable
chmod +x main.py 2>/dev/null || true

# Check for optional dependencies
echo ""
echo -e "${CYAN}Checking optional tools...${END}"

# Check for wget/curl
if command -v wget &> /dev/null; then
    echo -e "${GREEN}✓ wget found (for ISO downloads)${END}"
elif command -v curl &> /dev/null; then
    echo -e "${GREEN}✓ curl found (for ISO downloads)${END}"
else
    echo -e "${YELLOW}⚠ wget or curl recommended for downloading ISOs${END}"
fi

# Check cloud CLIs
if command -v aws &> /dev/null; then
    echo -e "${GREEN}✓ AWS CLI found${END}"
fi

if command -v az &> /dev/null; then
    echo -e "${GREEN}✓ Azure CLI found${END}"
fi

if command -v gcloud &> /dev/null; then
    echo -e "${GREEN}✓ Google Cloud SDK found${END}"
fi

if command -v doctl &> /dev/null; then
    echo -e "${GREEN}✓ DigitalOcean CLI found${END}"
fi

# Setup complete
echo ""
echo -e "${GREEN}${BOLD}╔═══════════════════════════════════════════════════════════╗${END}"
echo -e "${GREEN}${BOLD}║              ✓ Setup Complete!                          ║${END}"
echo -e "${GREEN}${BOLD}╚═══════════════════════════════════════════════════════════╝${END}"

echo ""
echo -e "${CYAN}You can now run Debo:${END}"
echo -e "${YELLOW}  ./main.py${END}              # Interactive mode"
echo -e "${YELLOW}  ./main.py --list${END}      # List all distributions"
echo -e "${YELLOW}  ./main.py --recommend${END} # Get recommendation"

echo ""
echo -e "${CYAN}For cloud deployments, ensure you have:${END}"
echo -e "${YELLOW}  - AWS CLI configured (aws configure)${END}"
echo -e "${YELLOW}  - Azure CLI logged in (az login)${END}"
echo -e "${YELLOW}  - GCP configured (gcloud init)${END}"

echo ""
read -p "$(echo -e ${GREEN}Launch Debo now? [Y/n]: ${END})" -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
    python3 main.py
else
    echo -e "${CYAN}Run ${YELLOW}python3 main.py${CYAN} when you're ready!${END}"
    echo -e "${GREEN}May the Penguin be with you! 🐧${END}"
fi
