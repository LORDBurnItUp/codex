# 🐧 Debo Usage Examples

This document provides practical examples for using Debo - The King of Penguins.

## Table of Contents

1. [Interactive Mode](#interactive-mode)
2. [Distribution Discovery](#distribution-discovery)
3. [Cloud Deployments](#cloud-deployments)
4. [Automated Installations](#automated-installations)
5. [Post-Installation Setup](#post-installation-setup)
6. [Advanced Use Cases](#advanced-use-cases)

---

## Interactive Mode

### Basic Launch

The easiest way to use Debo:

```bash
cd debo-linux-agent
python3 main.py
```

Navigate through the menu:
- Browse 25+ distributions
- Get personalized recommendations
- Download ISOs
- Deploy to cloud
- Generate configuration files

---

## Distribution Discovery

### List All Distributions

```bash
python3 main.py --list
```

This shows all distributions sorted by year (1993 to present).

### Get Recommendation

```bash
python3 main.py --recommend
```

Answer a few questions to get Debo's expert recommendation!

### Example Recommendation Flow

```
Q1: Experience level?
    → a) Complete beginner

Q2: Primary use case?
    → b) Development/Programming

Q3: What matters most?
    → d) Ease of use

Debo recommends:
  #1 - Pop!_OS (Optimized for developers)
  #2 - Ubuntu (Most documentation available)
  #3 - Fedora (Cutting-edge dev tools)
```

---

## Cloud Deployments

### AWS - Deploy Ubuntu Server

```bash
# Interactive
python3 main.py
# Select: Cloud Deployment → AWS → Ubuntu

# Or generate script programmatically:
python3 << 'EOF'
from utils.cloud_integrations import CloudIntegration

cloud = CloudIntegration("aws")
script = cloud.get_aws_deployment_script("ubuntu", region="us-west-2")

with open("deploy_aws_ubuntu.sh", "w") as f:
    f.write(script)

print("✓ Deployment script saved!")
EOF

chmod +x deploy_aws_ubuntu.sh
./deploy_aws_ubuntu.sh
```

**What this does:**
- Finds latest Ubuntu AMI
- Creates security group (SSH, HTTP, HTTPS)
- Launches t3.medium instance
- Outputs connection details

### Azure - Deploy Rocky Linux

```bash
# Ensure Azure CLI is logged in
az login

# Generate and run deployment
python3 << 'EOF'
from utils.cloud_integrations import CloudIntegration

cloud = CloudIntegration("azure")
script = cloud.get_azure_deployment_script("rocky", location="eastus")

with open("deploy_azure_rocky.sh", "w") as f:
    f.write(script)
EOF

chmod +x deploy_azure_rocky.sh
./deploy_azure_rocky.sh
```

### GCP - Deploy Debian

```bash
# Configure gcloud
gcloud auth login
gcloud config set project YOUR_PROJECT

python3 << 'EOF'
from utils.cloud_integrations import CloudIntegration

cloud = CloudIntegration("gcp")
script = cloud.get_gcp_deployment_script("debian", zone="us-central1-a")

with open("deploy_gcp_debian.sh", "w") as f:
    f.write(script)
EOF

chmod +x deploy_gcp_debian.sh
./deploy_gcp_debian.sh
```

### DigitalOcean - Deploy Fedora

```bash
# Set DO API token
export DIGITALOCEAN_ACCESS_TOKEN="your_token_here"

python3 << 'EOF'
from utils.cloud_integrations import CloudIntegration

cloud = CloudIntegration("digitalocean")
script = cloud.get_digitalocean_deployment_script("fedora", region="nyc3")

with open("deploy_do_fedora.sh", "w") as f:
    f.write(script)
EOF

chmod +x deploy_do_fedora.sh
./deploy_do_fedora.sh
```

---

## Automated Installations

### Generate Ubuntu Preseed Config

```python
from agents.debian_agent import DebianAgent

agent = DebianAgent()
preseed = agent.get_automated_install_script("ubuntu")

with open("ubuntu_preseed.cfg", "w") as f:
    f.write(preseed)

print("✓ Use this preseed for unattended Ubuntu installation")
```

### Generate RHEL/Fedora Kickstart

```python
from agents.redhat_agent import RedHatAgent

agent = RedHatAgent()
kickstart = agent.get_kickstart_config("fedora")

with open("fedora_kickstart.cfg", "w") as f:
    f.write(kickstart)

print("✓ Boot Fedora with: linux ks=http://yourserver/fedora_kickstart.cfg")
```

### Generate openSUSE AutoYaST

```python
from agents.suse_agent import SUSEAgent

agent = SUSEAgent()
autoyast = agent.get_autoyast_config("leap")

with open("opensuse_autoyast.xml", "w") as f:
    f.write(autoyast)

print("✓ Boot openSUSE with autoyast=http://yourserver/opensuse_autoyast.xml")
```

### Arch Linux Automated Install

```python
from agents.arch_agent import ArchAgent

agent = ArchAgent()

# Option 1: Full installation script
install_script = agent.get_arch_install_script()
with open("install_arch.sh", "w") as f:
    f.write(install_script)

# Option 2: archinstall JSON config
archinstall_config = agent.get_archinstall_config()
with open("archinstall_config.json", "w") as f:
    f.write(archinstall_config)

print("✓ Boot Arch ISO and run: ./install_arch.sh")
print("✓ Or use: archinstall --config archinstall_config.json")
```

---

## Post-Installation Setup

### Ubuntu Development Environment

```python
from agents.debian_agent import DebianAgent

agent = DebianAgent()
post_install = agent.post_install_setup("ubuntu")

with open("ubuntu_post_install.sh", "w") as f:
    f.write(post_install)

# Make executable
import os
os.chmod("ubuntu_post_install.sh", 0o755)

print("✓ Run on fresh Ubuntu install: ./ubuntu_post_install.sh")
```

**This script installs:**
- Docker & Docker Compose
- Development tools (git, build-essential)
- Modern CLI tools (fzf, ripgrep, bat, exa)
- VS Code
- Oh My Zsh
- Python, Node.js, Go
- And more!

### Fedora Workstation Setup

```python
from agents.redhat_agent import RedHatAgent

agent = RedHatAgent()
post_install = agent.post_install_setup("fedora")

with open("fedora_post_install.sh", "w") as f:
    f.write(post_install)

import os
os.chmod("fedora_post_install.sh", 0o755)
```

**Includes:**
- RPM Fusion repositories
- Development tools and compilers
- Virtualization (KVM/QEMU)
- Container tools (Docker, Podman)
- Firewall configuration
- Performance tuning

### Arch Gaming Setup

```python
from agents.arch_agent import ArchAgent

agent = ArchAgent()
gaming_setup = agent.get_gaming_setup()

with open("arch_gaming_setup.sh", "w") as f:
    f.write(gaming_setup)

import os
os.chmod("arch_gaming_setup.sh", 0o755)
```

**Gaming optimizations:**
- Steam, Lutris, Heroic Launcher
- ProtonGE for Windows games
- Performance tweaks
- MangoHud, gamemode
- Discord for gaming communication

---

## Advanced Use Cases

### Create Bootable USB

```python
from agents.debian_agent import DebianAgent

agent = DebianAgent()

# Download ISO
iso_path = agent.download_iso("ubuntu")

# Create bootable USB (DANGEROUS - erases device!)
device = "/dev/sdb"  # Check with 'lsblk' first!
agent.create_bootable_usb(iso_path, device)
```

**⚠️ WARNING:** This will erase all data on the USB device!

### Generate VM Configurations

```python
from agents.debian_agent import DebianAgent

agent = DebianAgent()
iso_path = "/path/to/ubuntu.iso"

vm_configs = agent.create_vm_config("Ubuntu Desktop", iso_path)

# VirtualBox
print("VirtualBox commands:")
print(vm_configs["virtualbox"])

# QEMU/KVM
print("\nQEMU command:")
print(vm_configs["qemu"])
```

### Terraform Infrastructure as Code

```python
from utils.cloud_integrations import CloudIntegration

cloud = CloudIntegration("aws")
terraform = cloud.get_terraform_config("ubuntu", "aws")

with open("main.tf", "w") as f:
    f.write(terraform)

print("✓ Run: terraform init && terraform apply")
```

### Gentoo Installation Guide

```python
from agents.independent_agent import IndependentAgent

agent = IndependentAgent()
gentoo_guide = agent.get_gentoo_install_guide()

print(gentoo_guide)
# Complete step-by-step guide for installing Gentoo from scratch!
```

### NixOS Declarative Config

```python
from agents.independent_agent import IndependentAgent

agent = IndependentAgent()
nixos_config = agent.get_nixos_config()

with open("configuration.nix", "w") as f:
    f.write(nixos_config)

print("✓ Copy to /etc/nixos/configuration.nix")
print("✓ Run: nixos-rebuild switch")
```

### Alpine Container-Optimized Setup

```python
from agents.independent_agent import IndependentAgent

agent = IndependentAgent()
alpine_setup = agent.get_alpine_setup()

with open("alpine_setup.sh", "w") as f:
    f.write(alpine_setup)

import os
os.chmod("alpine_setup.sh", 0o755)

print("✓ Perfect for Docker containers and embedded systems")
```

---

## Scripted Workflows

### Complete AWS Deployment Pipeline

```bash
#!/bin/bash
# Deploy Ubuntu to AWS with full post-installation

# Generate deployment script
python3 << 'EOF'
from utils.cloud_integrations import CloudIntegration
from agents.debian_agent import DebianAgent

# AWS deployment
cloud = CloudIntegration("aws")
deploy_script = cloud.get_aws_deployment_script("ubuntu")

# Post-install script
debian_agent = DebianAgent()
post_install = debian_agent.post_install_setup("ubuntu")

# Save both
with open("deploy_aws.sh", "w") as f:
    f.write(deploy_script)

with open("post_install.sh", "w") as f:
    f.write(post_install)

print("✓ Scripts generated!")
EOF

# Deploy
chmod +x deploy_aws.sh
./deploy_aws.sh

# Wait for instance
sleep 60

# Get IP from AWS
INSTANCE_IP=$(aws ec2 describe-instances \
    --filters "Name=tag:Name,Values=debo-ubuntu" \
    --query 'Reservations[0].Instances[0].PublicIpAddress' \
    --output text)

# Copy and run post-install
scp -i ~/.ssh/debo-key.pem post_install.sh ubuntu@$INSTANCE_IP:
ssh -i ~/.ssh/debo-key.pem ubuntu@$INSTANCE_IP 'bash post_install.sh'

echo "✓ Complete deployment finished!"
```

### Multi-Distribution Testing

```python
# Test deployment across multiple distributions

from agents.debian_agent import DebianAgent
from agents.redhat_agent import RedHatAgent
from agents.arch_agent import ArchAgent

distributions = {
    "ubuntu": DebianAgent(),
    "fedora": RedHatAgent(),
    "manjaro": ArchAgent()
}

for distro_name, agent in distributions.items():
    print(f"Generating setup for {distro_name}...")

    post_install = agent.post_install_setup(distro_name)
    filename = f"{distro_name}_setup.sh"

    with open(filename, "w") as f:
        f.write(post_install)

    import os
    os.chmod(filename, 0o755)

    print(f"✓ {filename} created")

print("\n✓ All distribution setups generated!")
```

---

## Tips & Tricks

### Check Distribution Details

```python
import json

with open("distros/distro_db.json") as f:
    db = json.load(f)

# Find specific distro
ubuntu = next(d for d in db["distributions"] if d["id"] == "ubuntu")

print(f"Name: {ubuntu['name']}")
print(f"Year: {ubuntu['year']}")
print(f"Family: {ubuntu['family']}")
print(f"Difficulty: {ubuntu['difficulty']}")
print(f"Use cases: {', '.join(ubuntu['use_cases'])}")
print(f"Website: {ubuntu['website']}")
```

### Custom Recommendation Engine

```python
from main import DeboLinuxAgent

debo = DeboLinuxAgent()

# Simulate answers
experience = 'b'  # Intermediate
use_case = 'b'    # Development
philosophy = 'b'  # Latest software

recommendations = debo._generate_recommendations(experience, use_case, philosophy)

for rec in recommendations:
    print(f"✓ {rec['distro']['name']}: {rec['reason']}")
```

---

## Troubleshooting

### ISO Download Fails

```bash
# Ensure wget or curl is installed
sudo apt install wget  # Debian/Ubuntu
sudo dnf install wget  # Fedora/RHEL
sudo pacman -S wget    # Arch

# Manual download
wget https://releases.ubuntu.com/22.04/ubuntu-22.04.3-desktop-amd64.iso
```

### Cloud CLI Not Found

```bash
# AWS
pip install awscli
aws configure

# Azure
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
az login

# GCP
# Follow: https://cloud.google.com/sdk/docs/install
gcloud init
```

---

🐧 **Debo says:** "May your installations be swift and your systems stable!" 👑
