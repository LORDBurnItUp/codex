#!/usr/bin/env python3
"""
Debo - Red Hat Family Installation Agent
Handles: RHEL, Fedora, CentOS Stream, Rocky Linux, AlmaLinux
"""

import subprocess
import os

class RedHatAgent:
    """Agent specialized in Red Hat-based distributions"""

    def __init__(self):
        self.family = "Red Hat"
        self.package_manager = "DNF/YUM"
        self.package_format = ".rpm"

    def check_requirements(self):
        """Check system requirements"""
        requirements = {
            "disk_space_gb": 20,
            "ram_gb": 2,
            "architecture": ["x86_64", "aarch64"]
        }
        return requirements

    def download_iso(self, distro_id, download_path="/tmp/debo_downloads"):
        """Download ISO for Red Hat-based distro"""
        os.makedirs(download_path, exist_ok=True)

        iso_urls = {
            "fedora": "https://download.fedoraproject.org/pub/fedora/linux/releases/39/Workstation/x86_64/iso/Fedora-Workstation-Live-x86_64-39.iso",
            "centos": "https://mirrors.centos.org/mirrorlist?path=/9-stream/BaseOS/x86_64/iso/CentOS-Stream-9-latest-x86_64-dvd1.iso&redirect=1&protocol=https",
            "rocky": "https://download.rockylinux.org/pub/rocky/9/isos/x86_64/Rocky-9.3-x86_64-minimal.iso",
            "alma": "https://repo.almalinux.org/almalinux/9/isos/x86_64/AlmaLinux-9.3-x86_64-minimal.iso",
            "rhel": "https://developers.redhat.com/products/rhel/download"
        }

        url = iso_urls.get(distro_id)
        if not url:
            return None

        filename = f"{distro_id}.iso"
        output_path = os.path.join(download_path, filename)

        print(f"📥 Downloading {distro_id} ISO...")

        try:
            subprocess.run([
                "wget", "-O", output_path, url, "--progress=bar:force"
            ], check=True)
            return output_path
        except subprocess.CalledProcessError:
            print("❌ Download failed.")
            return None

    def get_kickstart_config(self, distro_id):
        """Generate Kickstart file for automated installation"""

        kickstart = f"""#version=RHEL9
# Debo's Automated Kickstart Configuration for {distro_id.upper()}

# Use text mode install
text

# Keyboard layouts
keyboard --vckeymap=us --xlayouts='us'

# System language
lang en_US.UTF-8

# Network information
network --bootproto=dhcp --device=link --activate
network --hostname=debo-{distro_id}

# Use network installation
url --url="http://mirror.centos.org/centos/9-stream/BaseOS/x86_64/os/"

# Root password (change this!)
rootpw --iscrypted $6$rounds=4096$saltsalt$5wgvk9L7q8BQI9NnNgVs...
# User creation
user --name=debo --password=debo123 --iscrypted --gecos="Debo User" --groups=wheel

# System timezone
timezone America/New_York --utc

# Partition clearing information
clearpart --all --initlabel

# Disk partitioning information
autopart --type=lvm

# Bootloader configuration
bootloader --location=mbr --boot-drive=sda

# SELinux configuration
selinux --enforcing

# Firewall configuration
firewall --enabled --ssh

# Package selection
%packages
@^minimal-environment
@standard
@development-tools
git
curl
wget
vim
htop
python3
python3-pip
docker
%end

# Post-installation script
%post --log=/root/debo-install.log
#!/bin/bash

# Update system
dnf update -y

# Enable Docker
systemctl enable docker
systemctl start docker

# Install EPEL repository
dnf install -y epel-release

# Install additional tools
dnf install -y \\
    neofetch \\
    btop \\
    zsh \\
    fzf

# Install Oh My Zsh for debo user
sudo -u debo sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended

# Configure firewall
firewall-cmd --permanent --add-service=ssh
firewall-cmd --permanent --add-service=http
firewall-cmd --permanent --add-service=https
firewall-cmd --reload

# Optimize for performance
echo "vm.swappiness=10" >> /etc/sysctl.conf
sysctl -p

# Create welcome message
cat > /etc/motd << 'EOF'
╔════════════════════════════════════════╗
║  🐧 Debo's {distro_id.upper()} Installation  🐧  ║
║   The King of Penguins Welcomes You!   ║
╚════════════════════════════════════════╝
EOF

echo "✓ Debo's post-install configuration complete!" >> /root/debo-install.log

%end

# Reboot after installation
reboot
"""
        return kickstart

    def post_install_setup(self, distro_id):
        """Post-installation configuration script"""

        script = f"""#!/bin/bash
# Debo Post-Install Script for {distro_id.upper()}

echo "🐧 Debo's {distro_id.upper()} Post-Installation Setup"

# Update system
sudo dnf update -y

# Enable RPM Fusion repositories (Fedora)
if [ "{distro_id}" = "fedora" ]; then
    sudo dnf install -y \\
        https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm \\
        https://download1.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm
fi

# Enable EPEL (Enterprise Linux)
if [ "{distro_id}" != "fedora" ]; then
    sudo dnf install -y epel-release
fi

# Install development tools
sudo dnf groupinstall -y "Development Tools"
sudo dnf install -y \\
    git gh \\
    python3 python3-pip python3-devel \\
    nodejs npm \\
    golang rust cargo \\
    cmake ninja-build

# Install system tools
sudo dnf install -y \\
    htop btop \\
    neofetch \\
    vim neovim \\
    tmux screen \\
    zsh \\
    curl wget \\
    net-tools bind-utils \\
    fzf ripgrep fd-find bat

# Install containerization tools
sudo dnf install -y docker docker-compose podman buildah
sudo systemctl enable docker
sudo systemctl start docker
sudo usermod -aG docker $USER

# Install virtualization (if hardware supports it)
if grep -E 'vmx|svm' /proc/cpuinfo > /dev/null; then
    echo "Virtualization supported, installing KVM..."
    sudo dnf install -y @virtualization
    sudo systemctl enable libvirtd
    sudo systemctl start libvirtd
fi

# Configure firewall
sudo firewall-cmd --permanent --add-service=ssh
sudo firewall-cmd --reload

# Performance tuning
echo "vm.swappiness=10" | sudo tee -a /etc/sysctl.conf
echo "net.core.rmem_max=134217728" | sudo tee -a /etc/sysctl.conf
echo "net.core.wmem_max=134217728" | sudo tee -a /etc/sysctl.conf
sudo sysctl -p

# Install VS Code
sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
sudo sh -c 'echo -e "[code]\\nname=Visual Studio Code\\nbaseurl=https://packages.microsoft.com/yumrepos/vscode\\nenabled=1\\ngpgcheck=1\\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" > /etc/yum.repos.d/vscode.repo'
sudo dnf check-update
sudo dnf install -y code

# SELinux configuration (keep enforcing but allow common use cases)
sudo setsebool -P httpd_can_network_connect on
sudo setsebool -P httpd_can_network_connect_db on

echo "✓ Debo's {distro_id.upper()} setup complete!"
echo "✓ Please log out and back in for group changes to take effect."
"""
        return script

    def get_cloud_deploy_config(self, distro_id, cloud_provider):
        """Generate cloud deployment configurations"""

        if cloud_provider == "aws":
            ami_map = {
                "rhel": "RHEL-9.3_HVM-*-x86_64*",
                "fedora": "Fedora-Cloud-Base-39-*-x86_64-*",
                "rocky": "Rocky-9-*-x86_64-*",
                "alma": "AlmaLinux-9-*-x86_64-*"
            }
            return {
                "ami_search": ami_map.get(distro_id, "RHEL-9*"),
                "instance_type": "t3.medium",
                "user_data": self.post_install_setup(distro_id)
            }

        elif cloud_provider == "azure":
            return {
                "image": f"RedHat:RHEL:9_3:latest",
                "size": "Standard_B2s",
                "cloud_init": self.post_install_setup(distro_id)
            }

        elif cloud_provider == "gcp":
            return {
                "image_family": "rhel-9",
                "image_project": "rhel-cloud",
                "machine_type": "e2-medium",
                "startup_script": self.post_install_setup(distro_id)
            }

        return None

    def setup_podman(self):
        """Configure Podman as Docker alternative (popular in RHEL ecosystem)"""
        script = """#!/bin/bash
# Debo's Podman Setup Script

echo "🐧 Setting up Podman (Docker alternative for RHEL)"

# Install Podman
sudo dnf install -y podman podman-compose

# Create Docker alias
echo "alias docker='podman'" >> ~/.bashrc
echo "alias docker-compose='podman-compose'" >> ~/.bashrc

# Enable rootless Podman
systemctl --user enable podman.socket
systemctl --user start podman.socket

# Configure registries
sudo mkdir -p /etc/containers
cat << 'EOF' | sudo tee /etc/containers/registries.conf
[registries.search]
registries = ['docker.io', 'quay.io', 'registry.fedoraproject.org', 'registry.access.redhat.com']
EOF

echo "✓ Podman configured!"
echo "ℹ  Use 'docker' command (aliased to podman)"
"""
        return script

if __name__ == "__main__":
    agent = RedHatAgent()
    print(f"Red Hat Family Agent initialized")
    print(f"Package Manager: {agent.package_manager}")
