# 🐧 DEBO - The King of Penguins

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

```
╔═══════════════════════════════════════════════════════════════════════════════════╗
║                                                                                   ║
║            ████████╗ ███████╗██████╗  ██████╗                                      ║
║            ██╔═════╝ ██╔════╝██╔══██╗██╔═══██╗                                     ║
║            ██║  ███╗ █████╗  ██████╔╝██║   ██║                                     ║
║            ██║   ██║ ██╔══╝  ██╔══██╗██║   ██║                                     ║
║            ╚██████╔╝ ███████╗██████╔╝╚██████╔╝                                     ║
║             ╚═════╝  ╚══════╝╚═════╝  ╚═════╝                                      ║
║                                                                                   ║
║                    👑 KING OF THE PENGUINS - LINUX INSTALLATION MASTER 👑          ║
╚═══════════════════════════════════════════════════════════════════════════════════╝
```

## 🚀 What is Debo?

**Debo** is the ultimate Linux installation automation agent designed to make installing, learning, and deploying Linux distributions easier than ever. Whether you're a complete beginner or a seasoned sysadmin, Debo has you covered!

### ✨ Features

- 🎯 **25+ Linux Distributions** - From Slackware (1993) to the latest releases
- 🤖 **Intelligent Recommendations** - AI-powered distribution selection based on your needs
- 💿 **Automated Installation** - Generate preseed, kickstart, AutoYaST configs
- ☁️ **Cloud Deployment** - One-click deployment to AWS, Azure, GCP, DigitalOcean
- 🔧 **Bootable USB Creation** - Create installation media automatically
- 📦 **Post-Install Scripts** - Optimize and configure your system after installation
- 📚 **Educational** - Learn what each distro is for and why you'd choose it
- 🎨 **Beautiful CLI** - Modern, colorful terminal interface

## 📋 Table of Contents

- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [Supported Distributions](#-supported-distributions)
- [Usage](#-usage)
- [Cloud Deployment](#️-cloud-deployment)
- [Architecture](#-architecture)
- [Contributing](#-contributing)

## ⚡ Quick Start

```bash
# Clone the repository
git clone <repo-url>
cd debo-linux-agent

# Install dependencies (optional, uses only Python stdlib)
python3 -m pip install -r requirements.txt

# Run Debo
python3 main.py
```

That's it! Debo will guide you through the rest.

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- (Optional) Cloud CLI tools for cloud deployments:
  - AWS CLI (`aws`)
  - Azure CLI (`az`)
  - Google Cloud SDK (`gcloud`)
  - DigitalOcean CLI (`doctl`)

### System Requirements

- Linux, macOS, or WSL2 on Windows
- 2GB RAM minimum
- Internet connection for ISO downloads

## 🐧 Supported Distributions

Debo supports **25+ Linux distributions** across 5 families:

### Debian Family
- Debian (1993) - Rock-solid stability
- Ubuntu (2004) - Most popular desktop Linux
- Linux Mint (2006) - User-friendly for Windows refugees
- Pop!_OS (2017) - Optimized for developers and creators
- elementary OS (2011) - Beautiful MacOS-like experience
- Kali Linux (2013) - Penetration testing and security
- Zorin OS (2009) - Professional Windows alternative
- MX Linux (2014) - Efficient and feature-rich

### Red Hat Family
- Red Hat Enterprise Linux (1994) - Enterprise standard
- Fedora (2003) - Cutting-edge innovation
- CentOS Stream (2004) - RHEL upstream
- Rocky Linux (2021) - CentOS successor
- AlmaLinux (2021) - Community RHEL alternative

### Arch Family
- Arch Linux (2002) - Rolling release, DIY approach
- Manjaro (2011) - User-friendly Arch
- EndeavourOS (2019) - Near-pure Arch with installer
- Garuda Linux (2020) - Performance-tuned gaming distro

### SUSE Family
- openSUSE Leap - Stable, enterprise-grade
- openSUSE Tumbleweed - Rolling release
- SUSE Linux Enterprise - Commercial support

### Independent
- Slackware (1993) - Oldest surviving distribution
- Gentoo (2002) - Compile everything from source
- Void Linux (2008) - Independent, runit-based
- NixOS (2003) - Declarative, reproducible
- Alpine Linux (2005) - Ultra-lightweight, container-focused

## 🎮 Usage

### Interactive Mode (Recommended)

```bash
python3 main.py
```

Navigate through the beautiful menu system:

1. **Browse Distributions** - Explore all 25+ distros sorted by year
2. **Get Recommendation** - Answer a few questions, get perfect distro match
3. **Download & Install** - Download ISOs, create bootable media, generate configs
4. **Cloud Deployment** - Deploy to AWS, Azure, GCP, or DigitalOcean
5. **Learning Resources** - Understand Linux better

### Command-Line Mode

```bash
# List all distributions
python3 main.py --list

# Get a recommendation
python3 main.py --recommend

# Show version
python3 main.py --version
```

### Agent-Specific Operations

#### Debian Family Agent

```python
from agents.debian_agent import DebianAgent

agent = DebianAgent()

# Download Ubuntu ISO
iso_path = agent.download_iso("ubuntu")

# Generate preseed config for automated install
preseed = agent.get_automated_install_script("ubuntu")

# Get post-installation script
post_install = agent.post_install_setup("ubuntu")

# Generate cloud deployment config
aws_config = agent.get_cloud_deploy_config("ubuntu", "aws")
```

#### Arch Family Agent

```python
from agents.arch_agent import ArchAgent

agent = ArchAgent()

# Get Arch installation script
install_script = agent.get_arch_install_script()

# Get gaming setup script
gaming = agent.get_gaming_setup()

# Generate archinstall configuration
config = agent.get_archinstall_config()
```

## ☁️ Cloud Deployment

Debo can automatically deploy Linux distributions to major cloud providers!

### AWS Deployment

```bash
# From Debo menu: Cloud Deployment → AWS → Select distro
# Or generate script:
python3 -c "from utils.cloud_integrations import CloudIntegration; \
            print(CloudIntegration('aws').get_aws_deployment_script('ubuntu'))" \
            > deploy.sh
chmod +x deploy.sh
./deploy.sh
```

### Azure Deployment

```bash
# Ensure Azure CLI is installed and logged in
az login

# Deploy through Debo menu or generate script
python3 -c "from utils.cloud_integrations import CloudIntegration; \
            print(CloudIntegration('azure').get_azure_deployment_script('ubuntu'))" \
            > deploy-azure.sh
chmod +x deploy-azure.sh
./deploy-azure.sh
```

### GCP Deployment

```bash
# Ensure gcloud CLI is configured
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Deploy through Debo menu
python3 main.py
# Select: Cloud Deployment → GCP → Select distro
```

### Terraform Support

Debo can generate Terraform configurations for infrastructure-as-code:

```python
from utils.cloud_integrations import CloudIntegration

cloud = CloudIntegration("aws")
terraform_config = cloud.get_terraform_config("ubuntu", "aws")

# Save to main.tf and run:
# terraform init
# terraform plan
# terraform apply
```

## 🏗️ Architecture

```
debo-linux-agent/
├── main.py                 # Main orchestrator and CLI interface
├── agents/                 # Distribution family agents
│   ├── debian_agent.py     # Debian/Ubuntu/Mint/Pop!_OS/etc.
│   ├── redhat_agent.py     # RHEL/Fedora/Rocky/Alma/CentOS
│   ├── arch_agent.py       # Arch/Manjaro/EndeavourOS/Garuda
│   ├── suse_agent.py       # openSUSE/SLES
│   └── independent_agent.py # Slackware/Gentoo/Void/NixOS/Alpine
├── distros/
│   └── distro_db.json      # Complete distribution database
├── utils/
│   ├── banner.py           # Epic ASCII art and UI components
│   └── cloud_integrations.py # Cloud deployment automation
├── config/
│   └── api_keys.example.json # Cloud API key template
└── scripts/                # Generated scripts stored here
```

### Agent System

Each distribution family has a specialized agent that knows:

- How to download and verify ISOs
- How to create automated installation configurations
- How to optimize post-installation
- How to deploy to cloud providers
- Package manager specifics
- Best practices for that family

## 🎯 Use Cases

### For Beginners
- Get recommended distro based on your needs
- Understand what each distribution is for
- Automated installation removes complexity
- Post-install scripts set up your system perfectly

### For Developers
- Quick cloud deployment for testing
- Generate automated install configs
- Pre-configured development environments
- Docker/containerization ready

### For System Administrators
- Deploy production servers rapidly
- Standardized configurations
- Cloud automation for scalability
- Infrastructure as code with Terraform

### For Students
- Learn about different Linux distributions
- Understand installation processes
- Explore system administration
- Experiment with VMs and cloud

## 🤝 Contributing

Debo welcomes contributions! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Adding a New Distribution

1. Add entry to `distros/distro_db.json`
2. Add download URL and configuration to appropriate family agent
3. Test the installation process
4. Update documentation

## 📝 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- The Linux community for creating amazing distributions
- Distribution maintainers who make Linux possible
- Tux, the original Linux penguin
- You, for using Debo! 🐧

## 📞 Support

- **Issues**: Open an issue on GitHub
- **Discussions**: Start a discussion for questions
- **Documentation**: Check the docs/ folder

## 🎉 Fun Facts

- Debo knows about **25+ distributions** spanning **32 years** (1993-2025)
- The oldest supported distro is **Slackware** from 1993
- The newest additions are **Rocky** and **Alma** from 2021
- Debo can deploy to **4 cloud providers** automatically
- The Gentoo installation guide is comprehensive enough to actually work! 😄

---

```
╔════════════════════════════════════════════════════════════╗
║  Made with ❤️  by The King of Penguins                    ║
║  "Making Linux accessible to everyone, one install at a   ║
║   time!"                                                   ║
╚════════════════════════════════════════════════════════════╝
```

**Long live the penguin! 🐧👑**
