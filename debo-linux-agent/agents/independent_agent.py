#!/usr/bin/env python3
"""
Debo - Independent Distributions Agent
Handles: Slackware, Gentoo, Void Linux, NixOS, Alpine
"""

import subprocess
import os

class IndependentAgent:
    """Agent specialized in independent distributions with unique approaches"""

    def __init__(self):
        self.family = "Independent"
        self.supported_distros = ["slackware", "gentoo", "void", "nixos", "alpine"]

    def check_requirements(self):
        """Check system requirements"""
        requirements = {
            "disk_space_gb": 20,
            "ram_gb": 2,
            "architecture": ["x86_64"],
            "patience": "Maximum (especially for Gentoo!)"
        }
        return requirements

    def download_iso(self, distro_id, download_path="/tmp/debo_downloads"):
        """Download ISO for independent distro"""
        os.makedirs(download_path, exist_ok=True)

        iso_urls = {
            "slackware": "https://slackware.osuosl.org/slackware-iso/slackware64-15.0-iso/slackware64-15.0-install-dvd.iso",
            "gentoo": "https://distfiles.gentoo.org/releases/amd64/autobuilds/current-install-amd64-minimal/install-amd64-minimal-20240102T164830Z.iso",
            "void": "https://repo-default.voidlinux.org/live/current/void-live-x86_64-20230628-xfce.iso",
            "nixos": "https://channels.nixos.org/nixos-23.11/latest-nixos-minimal-x86_64-linux.iso",
            "alpine": "https://dl-cdn.alpinelinux.org/alpine/v3.19/releases/x86_64/alpine-standard-3.19.0-x86_64.iso"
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

    def get_gentoo_install_guide(self):
        """Gentoo installation guide (this is an adventure!)"""
        guide = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    🐧 Debo's Gentoo Installation Guide 🐧                    ║
║                         "Patience, Young Padawan"                             ║
╚═══════════════════════════════════════════════════════════════════════════════╝

WARNING: Gentoo installation takes TIME. You will compile EVERYTHING from source.
This can take 4-12+ hours depending on your hardware. But you'll learn SO MUCH!

Step 1: Boot the Gentoo LiveCD
  - Boot from the ISO
  - Verify network: ping gentoo.org

Step 2: Prepare Disks
  fdisk /dev/sda
    - Create partitions:
      /dev/sda1 - 512M - EFI (type: EFI System)
      /dev/sda2 - rest  - Linux filesystem

  mkfs.vfat -F32 /dev/sda1
  mkfs.ext4 /dev/sda2

  mount /dev/sda2 /mnt/gentoo
  mkdir /mnt/gentoo/boot
  mount /dev/sda1 /mnt/gentoo/boot

Step 3: Download Stage3 Tarball
  cd /mnt/gentoo
  links https://www.gentoo.org/downloads/
  # Download stage3-amd64-openrc-*.tar.xz

  tar xpvf stage3-*.tar.xz --xattrs-include='*.*' --numeric-owner

Step 4: Configure Portage (Gentoo's package manager)
  mirrorselect -i -o >> /mnt/gentoo/etc/portage/make.conf
  mkdir --parents /mnt/gentoo/etc/portage/repos.conf
  cp /mnt/gentoo/usr/share/portage/config/repos.conf \\
     /mnt/gentoo/etc/portage/repos.conf/gentoo.conf

  # Edit make.conf for optimization:
  nano /mnt/gentoo/etc/portage/make.conf
    COMMON_FLAGS="-O2 -pipe -march=native"
    MAKEOPTS="-j$(nproc)"  # Use all CPU cores

Step 5: Chroot and Install Base System
  cp --dereference /etc/resolv.conf /mnt/gentoo/etc/
  mount --types proc /proc /mnt/gentoo/proc
  mount --rbind /sys /mnt/gentoo/sys
  mount --make-rslave /mnt/gentoo/sys
  mount --rbind /dev /mnt/gentoo/dev
  mount --make-rslave /mnt/gentoo/dev
  mount --bind /run /mnt/gentoo/run
  mount --make-slave /mnt/gentoo/run

  chroot /mnt/gentoo /bin/bash
  source /etc/profile
  export PS1="(chroot) ${PS1}"

  # Sync Portage tree (this downloads the package database)
  emerge-webrsync
  emerge --sync

Step 6: Configure System
  echo "America/New_York" > /etc/timezone
  emerge --config sys-libs/timezone-data

  nano /etc/locale.gen
    # Uncomment: en_US.UTF-8 UTF-8
  locale-gen
  eselect locale list
  eselect locale set <number for en_US.UTF-8>

Step 7: Install Kernel (THE BIG ONE - this takes time!)

  Option A: Genkernel (automated)
    emerge sys-kernel/gentoo-sources
    emerge sys-kernel/genkernel
    genkernel all

  Option B: Manual (for the brave)
    emerge sys-kernel/gentoo-sources
    cd /usr/src/linux
    make menuconfig  # Configure your kernel
    make -j$(nproc)   # Compile kernel
    make modules_install
    make install

Step 8: Install System Tools
  emerge sys-boot/grub:2
  grub-install --target=x86_64-efi --efi-directory=/boot
  grub-mkconfig -o /boot/grub/grub.cfg

  emerge net-misc/dhcpcd
  rc-update add dhcpcd default

  emerge app-admin/sudo
  emerge app-editors/vim
  emerge net-misc/openssh
  rc-update add sshd default

Step 9: Configure System
  passwd  # Set root password
  useradd -m -G users,wheel,audio,video -s /bin/bash debo
  passwd debo

  # Enable sudo
  EDITOR=vim visudo
    # Uncomment: %wheel ALL=(ALL:ALL) ALL

Step 10: Reboot
  exit
  cd
  umount -l /mnt/gentoo/dev{/shm,/pts,}
  umount -R /mnt/gentoo
  reboot

CONGRATULATIONS! You've installed Gentoo! 🎉
Now you can truly say: "I use Gentoo, btw" 😎

Post-install, run Debo's Gentoo setup script for extra goodness!
"""
        return guide

    def get_nixos_config(self):
        """NixOS declarative configuration"""
        config = """# Debo's NixOS Configuration
# Edit this file and run 'nixos-rebuild switch' to apply changes

{ config, pkgs, ... }:

{
  imports = [ ./hardware-configuration.nix ];

  # Bootloader
  boot.loader.systemd-boot.enable = true;
  boot.loader.efi.canTouchEfiVariables = true;

  # Networking
  networking.hostName = "debo-nixos";
  networking.networkmanager.enable = true;

  # Timezone and locale
  time.timeZone = "America/New_York";
  i18n.defaultLocale = "en_US.UTF-8";

  # Desktop Environment
  services.xserver = {
    enable = true;
    displayManager.gdm.enable = true;
    desktopManager.gnome.enable = true;
    layout = "us";
  };

  # Sound
  sound.enable = true;
  hardware.pulseaudio.enable = true;

  # Users
  users.users.debo = {
    isNormalUser = true;
    description = "Debo User";
    extraGroups = [ "networkmanager" "wheel" "docker" ];
    shell = pkgs.zsh;
  };

  # System packages (declaratively defined!)
  environment.systemPackages = with pkgs; [
    vim
    neovim
    git
    wget
    curl
    htop
    btop
    neofetch
    firefox
    vscode
    docker
    docker-compose
    python3
    nodejs
    go
    rustc
    cargo
    zsh
    oh-my-zsh
    fzf
    ripgrep
    fd
    bat
    exa
  ];

  # Enable Docker
  virtualisation.docker.enable = true;

  # Enable SSH
  services.openssh.enable = true;

  # Enable firewall
  networking.firewall = {
    enable = true;
    allowedTCPPorts = [ 22 80 443 ];
  };

  # Zsh configuration
  programs.zsh = {
    enable = true;
    ohMyZsh = {
      enable = true;
      theme = "robbyrussell";
      plugins = [ "git" "docker" "sudo" ];
    };
  };

  # Auto-upgrade
  system.autoUpgrade.enable = true;
  system.autoUpgrade.allowReboot = false;

  # This value determines the NixOS release version
  system.stateVersion = "23.11";
}

# The beauty of NixOS:
# - This entire file defines your system
# - Changes are atomic and rollback-able
# - Reproducible across machines
# - Version controlled configuration
#
# Debo approves! 🐧👑
"""
        return config

    def get_alpine_setup(self):
        """Alpine Linux setup script"""
        script = """#!/bin/sh
# Debo's Alpine Linux Setup Script

echo "🐧 Debo's Alpine Linux Setup"
echo "Lightweight, Security-focused, Container-ready!"

# Update system
apk update
apk upgrade

# Install essential packages
apk add \\
    bash bash-completion \\
    vim nano \\
    git curl wget \\
    htop \\
    docker docker-compose \\
    python3 py3-pip \\
    nodejs npm \\
    go \\
    zsh zsh-vcs

# Enable and start Docker
rc-update add docker boot
service docker start

# Install development tools
apk add \\
    build-base \\
    linux-headers \\
    cmake \\
    make

# Setup user
adduser -D debo
echo "debo:debo123" | chpasswd
addgroup debo wheel
addgroup debo docker

# Enable sudo
apk add sudo
echo "%wheel ALL=(ALL) ALL" > /etc/sudoers.d/wheel

# Configure SSH
rc-update add sshd
/etc/init.d/sshd start

# Performance optimization (Alpine is already minimal!)
echo "vm.swappiness=10" >> /etc/sysctl.conf
sysctl -p

echo "✓ Alpine setup complete!"
echo "💡 Alpine uses OpenRC, not systemd"
echo "💡 Package manager: apk (Alpine Package Keeper)"
echo "💡 Search packages: apk search <name>"
echo "💡 Install package: apk add <name>"
"""
        return script

    def get_void_setup(self):
        """Void Linux setup script"""
        script = """#!/bin/bash
# Debo's Void Linux Setup Script

echo "🐧 Debo's Void Linux Setup"
echo "Rolling release, runit init, XBPS package manager!"

# Update system
sudo xbps-install -Su

# Install essential packages
sudo xbps-install -y \\
    void-repo-nonfree \\
    void-repo-multilib \\
    git curl wget \\
    vim neovim \\
    htop btop \\
    docker docker-compose \\
    python3 python3-pip \\
    nodejs \\
    go \\
    rust cargo \\
    zsh zsh-completions \\
    fzf ripgrep fd bat

# Enable services (using runit, not systemd!)
sudo ln -s /etc/sv/docker /var/service/
sudo ln -s /etc/sv/sshd /var/service/

# Add user to docker group
sudo usermod -aG docker $USER

# Install Oh My Zsh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended

echo "✓ Void Linux setup complete!"
echo "💡 Void uses runit, not systemd"
echo "💡 Package manager: xbps"
echo "💡 Search: xbps-query -Rs <name>"
echo "💡 Install: sudo xbps-install <name>"
echo "💡 Update: sudo xbps-install -Su"
"""
        return script

if __name__ == "__main__":
    agent = IndependentAgent()
    print(f"Independent Distributions Agent initialized")
    print(f"Supported: {', '.join(agent.supported_distros)}")
