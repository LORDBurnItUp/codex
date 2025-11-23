#!/usr/bin/env python3
"""
Debo - Debian Family Installation Agent
Handles: Debian, Ubuntu, Linux Mint, Pop!_OS, elementary OS, Kali, Zorin, MX Linux
"""

import subprocess
import os
import sys
from pathlib import Path

class DebianAgent:
    """Agent specialized in Debian-based distributions"""

    def __init__(self):
        self.family = "Debian"
        self.package_manager = "APT"
        self.package_format = ".deb"

    def check_requirements(self):
        """Check system requirements for installation"""
        requirements = {
            "disk_space_gb": 25,
            "ram_gb": 2,
            "architecture": ["x86_64", "aarch64"]
        }
        return requirements

    def download_iso(self, distro_id, download_path="/tmp/debo_downloads"):
        """Download ISO for Debian-based distro"""
        os.makedirs(download_path, exist_ok=True)

        # ISO download URLs
        iso_urls = {
            "debian": "https://cdimage.debian.org/debian-cd/current/amd64/iso-cd/debian-12.4.0-amd64-netinst.iso",
            "ubuntu": "https://releases.ubuntu.com/22.04/ubuntu-22.04.3-desktop-amd64.iso",
            "mint": "https://mirrors.layeronline.com/linuxmint/stable/21.2/linuxmint-21.2-cinnamon-64bit.iso",
            "popos": "https://iso.pop-os.org/22.04/amd64/intel/37/pop-os_22.04_amd64_intel_37.iso",
            "elementary": "https://ams3.dl.elementary.io/download/",
            "kali": "https://cdimage.kali.org/kali-2024.1/kali-linux-2024.1-installer-amd64.iso",
            "zorin": "https://zorinos.com/download/17/core/",
            "mx": "https://sourceforge.net/projects/mx-linux/files/Final/MX-23/MX-23_x64.iso"
        }

        url = iso_urls.get(distro_id)
        if not url:
            return None

        filename = f"{distro_id}.iso"
        output_path = os.path.join(download_path, filename)

        print(f"📥 Downloading {distro_id} ISO...")
        print(f"   URL: {url}")
        print(f"   Output: {output_path}")

        # Use wget or curl for download
        try:
            subprocess.run([
                "wget", "-O", output_path, url, "--progress=bar:force"
            ], check=True)
            return output_path
        except subprocess.CalledProcessError:
            try:
                subprocess.run([
                    "curl", "-L", "-o", output_path, url, "--progress-bar"
                ], check=True)
                return output_path
            except subprocess.CalledProcessError:
                print("❌ Download failed. Please install wget or curl.")
                return None

    def create_bootable_usb(self, iso_path, device):
        """Create bootable USB from ISO"""
        print(f"🔥 Creating bootable USB on {device}...")
        print("⚠️  WARNING: This will ERASE all data on the device!")

        confirm = input(f"Type 'YES' to continue with {device}: ")
        if confirm != "YES":
            print("❌ Cancelled.")
            return False

        try:
            # Unmount device if mounted
            subprocess.run(["umount", f"{device}*"], stderr=subprocess.DEVNULL)

            # Write ISO to device using dd
            print("🔥 Writing ISO to USB (this may take several minutes)...")
            subprocess.run([
                "sudo", "dd",
                f"if={iso_path}",
                f"of={device}",
                "bs=4M",
                "status=progress",
                "conv=fsync"
            ], check=True)

            print("✓ Bootable USB created successfully!")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to create bootable USB: {e}")
            return False

    def create_vm_config(self, distro_name, iso_path):
        """Generate VM configuration for VirtualBox/QEMU"""
        vm_configs = {
            "virtualbox": f"""
# VirtualBox Configuration for {distro_name}
VBoxManage createvm --name "{distro_name}" --ostype "Debian_64" --register
VBoxManage modifyvm "{distro_name}" --memory 4096 --vram 128 --cpus 2
VBoxManage createhd --filename "{distro_name}.vdi" --size 30720
VBoxManage storagectl "{distro_name}" --name "SATA Controller" --add sata --bootable on
VBoxManage storageattach "{distro_name}" --storagectl "SATA Controller" --port 0 --device 0 --type hdd --medium "{distro_name}.vdi"
VBoxManage storagectl "{distro_name}" --name "IDE Controller" --add ide
VBoxManage storageattach "{distro_name}" --storagectl "IDE Controller" --port 0 --device 0 --type dvddrive --medium "{iso_path}"
VBoxManage modifyvm "{distro_name}" --nic1 nat
VBoxManage modifyvm "{distro_name}" --audio pulse --audiocontroller ac97
VBoxManage modifyvm "{distro_name}" --graphicscontroller vmsvga
            """,
            "qemu": f"""
# QEMU/KVM Configuration for {distro_name}
qemu-img create -f qcow2 {distro_name}.qcow2 30G
qemu-system-x86_64 \\
    -enable-kvm \\
    -m 4096 \\
    -smp 2 \\
    -hda {distro_name}.qcow2 \\
    -cdrom {iso_path} \\
    -boot d \\
    -vga virtio \\
    -display sdl
            """
        }
        return vm_configs

    def get_automated_install_script(self, distro_id):
        """Generate automated installation script (preseed for Debian/Ubuntu)"""

        preseed_configs = {
            "debian": """
# Debian Preseed Configuration - Automated Installation
d-i debian-installer/locale string en_US.UTF-8
d-i keyboard-configuration/xkb-keymap select us

# Network configuration
d-i netcfg/choose_interface select auto
d-i netcfg/get_hostname string debian-debo
d-i netcfg/get_domain string localdomain

# Mirror settings
d-i mirror/country string manual
d-i mirror/http/hostname string deb.debian.org
d-i mirror/http/directory string /debian
d-i mirror/http/proxy string

# Account setup
d-i passwd/user-fullname string Debo User
d-i passwd/username string debo
d-i passwd/user-password password debo123
d-i passwd/user-password-again password debo123
d-i passwd/root-password password root123
d-i passwd/root-password-again password root123

# Clock and time zone
d-i clock-setup/utc boolean true
d-i time/zone string US/Eastern

# Partitioning
d-i partman-auto/method string regular
d-i partman-auto/choose_recipe select atomic
d-i partman/confirm_write_new_label boolean true
d-i partman/choose_partition select finish
d-i partman/confirm boolean true
d-i partman/confirm_nooverwrite boolean true

# Package selection
tasksel tasksel/first multiselect standard, desktop, gnome-desktop
d-i pkgsel/include string openssh-server build-essential
d-i pkgsel/upgrade select full-upgrade

# Boot loader
d-i grub-installer/only_debian boolean true
d-i grub-installer/bootdev string default

# Finish
d-i finish-install/reboot_in_progress note
            """,

            "ubuntu": """
# Ubuntu Autoinstall Configuration (subiquity)
autoinstall:
  version: 1
  locale: en_US.UTF-8
  keyboard:
    layout: us
  network:
    network:
      version: 2
      ethernets:
        any:
          match:
            name: e*
          dhcp4: yes
  identity:
    hostname: ubuntu-debo
    username: debo
    password: $6$rounds=4096$saltsalt$hashed_password
  ssh:
    install-server: yes
    allow-pw: yes
  storage:
    layout:
      name: lvm
  packages:
    - build-essential
    - git
    - curl
    - vim
    - htop
  late-commands:
    - echo 'Debo installation complete!' > /target/etc/motd
            """
        }

        return preseed_configs.get(distro_id, preseed_configs["debian"])

    def post_install_setup(self, distro_id):
        """Post-installation configuration and optimization"""

        post_install_scripts = {
            "ubuntu": """#!/bin/bash
# Debo Post-Install Script for Ubuntu

echo "🐧 Debo's Ubuntu Post-Installation Setup"

# Update system
sudo apt update && sudo apt upgrade -y

# Install essential tools
sudo apt install -y \\
    build-essential git curl wget vim neovim \\
    htop btop neofetch \\
    software-properties-common \\
    python3-pip python3-venv \\
    nodejs npm \\
    docker.io docker-compose \\
    zsh

# Install Oh My Zsh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended

# Install modern CLI tools
sudo apt install -y \\
    fzf ripgrep bat exa fd-find

# Enable and start Docker
sudo systemctl enable docker
sudo systemctl start docker
sudo usermod -aG docker $USER

# Install VS Code
wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
sudo install -D -o root -g root -m 644 packages.microsoft.gpg /etc/apt/keyrings/packages.microsoft.gpg
sudo sh -c 'echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/keyrings/packages.microsoft.gpg] https://packages.microsoft.com/repos/code stable main" > /etc/apt/sources.list.d/vscode.list'
rm -f packages.microsoft.gpg
sudo apt update
sudo apt install -y code

# Optimize for SSD (if applicable)
if [ -b /dev/sda ] && sudo hdparm -I /dev/sda | grep -q "Solid State"; then
    echo "SSD detected, enabling TRIM..."
    sudo systemctl enable fstrim.timer
fi

# Set up firewall
sudo ufw enable
sudo ufw allow ssh

echo "✓ Debo's setup complete! Please reboot."
            """,

            "popos": """#!/bin/bash
# Debo Post-Install Script for Pop!_OS

echo "🐧 Debo's Pop!_OS Post-Installation Setup"

# Pop!_OS comes well-configured, but we'll add some extras

# Update system
sudo apt update && sudo apt upgrade -y

# Gaming setup (if NVIDIA GPU)
if lspci | grep -i nvidia > /dev/null; then
    echo "NVIDIA GPU detected, installing gaming tools..."
    sudo apt install -y steam-installer lutris gamemode
fi

# Development tools
sudo apt install -y \\
    build-essential git gh \\
    python3-pip python3-venv \\
    nodejs npm \\
    golang rustc cargo

# Data science tools
sudo apt install -y \\
    python3-numpy python3-pandas python3-matplotlib \\
    jupyter-notebook

# Enable tiling mode (Pop Shell)
gnome-extensions enable pop-shell@system76.com

echo "✓ Pop!_OS optimized for productivity!"
            """
        }

        return post_install_scripts.get(distro_id, post_install_scripts["ubuntu"])

    def get_cloud_deploy_config(self, distro_id, cloud_provider):
        """Generate cloud deployment configurations"""

        if cloud_provider == "aws":
            return {
                "ami_search": f"{distro_id.capitalize()} Server 22.04 LTS",
                "instance_type": "t3.medium",
                "user_data": self.post_install_setup(distro_id)
            }
        elif cloud_provider == "azure":
            return {
                "image": f"Canonical:0001-com-ubuntu-server-jammy:22_04-lts:latest",
                "size": "Standard_B2s",
                "cloud_init": self.post_install_setup(distro_id)
            }
        elif cloud_provider == "gcp":
            return {
                "image_family": "ubuntu-2204-lts",
                "image_project": "ubuntu-os-cloud",
                "machine_type": "e2-medium",
                "startup_script": self.post_install_setup(distro_id)
            }

        return None

if __name__ == "__main__":
    agent = DebianAgent()
    print(f"Debian Family Agent initialized")
    print(f"Package Manager: {agent.package_manager}")
    print(f"Package Format: {agent.package_format}")
