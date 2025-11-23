#!/usr/bin/env python3
"""
Debo - Arch Family Installation Agent
Handles: Arch Linux, Manjaro, EndeavourOS, Garuda Linux
"""

import subprocess
import os

class ArchAgent:
    """Agent specialized in Arch-based distributions"""

    def __init__(self):
        self.family = "Arch"
        self.package_manager = "pacman"
        self.package_format = ".pkg.tar.zst"
        self.aur_helper = "yay"

    def check_requirements(self):
        """Check system requirements"""
        requirements = {
            "disk_space_gb": 20,
            "ram_gb": 2,
            "architecture": ["x86_64"]
        }
        return requirements

    def download_iso(self, distro_id, download_path="/tmp/debo_downloads"):
        """Download ISO for Arch-based distro"""
        os.makedirs(download_path, exist_ok=True)

        iso_urls = {
            "arch": "https://mirror.rackspace.com/archlinux/iso/latest/archlinux-x86_64.iso",
            "manjaro": "https://download.manjaro.org/kde/22.1.3/manjaro-kde-22.1.3-minimal-230529-linux61.iso",
            "endeavouros": "https://github.com/endeavouros-team/ISO/releases/latest/download/EndeavourOS_Artemis_nova-03-2024_R1.iso",
            "garuda": "https://iso.builds.garudalinux.org/iso/latest/garuda/dr460nized/latest.iso"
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

    def get_archinstall_config(self):
        """Generate archinstall configuration for automated Arch installation"""

        config = """{
    "audio": "pipewire",
    "bootloader": "grub-install",
    "config_version": "2.5.6",
    "debug": false,
    "disk_config": {
        "device_modifications": [
            {
                "device": "/dev/sda",
                "partitions": [
                    {
                        "btrfs": [],
                        "filesystem": {
                            "format": "fat32"
                        },
                        "flags": [
                            "Boot"
                        ],
                        "mount_options": [],
                        "mountpoint": "/boot",
                        "obj_id": "boot_partition",
                        "size": {
                            "sector_size": null,
                            "unit": "MiB",
                            "value": 512
                        },
                        "start": {
                            "sector_size": null,
                            "unit": "MiB",
                            "value": 1
                        },
                        "type": "primary"
                    },
                    {
                        "btrfs": [
                            {
                                "mountpoint": "/",
                                "name": "@"
                            },
                            {
                                "mountpoint": "/home",
                                "name": "@home"
                            }
                        ],
                        "filesystem": {
                            "format": "btrfs"
                        },
                        "flags": [],
                        "mount_options": [
                            "compress=zstd"
                        ],
                        "mountpoint": null,
                        "obj_id": "root_partition",
                        "size": {
                            "sector_size": null,
                            "unit": "B",
                            "value": "100%"
                        },
                        "start": {
                            "sector_size": null,
                            "unit": "MiB",
                            "value": 513
                        },
                        "type": "primary"
                    }
                ],
                "wipe": true
            }
        ]
    },
    "disk_encryption": null,
    "hostname": "debo-arch",
    "kernels": [
        "linux",
        "linux-lts"
    ],
    "keyboard_layout": "us",
    "locale_config": {
        "kb_layout": "us",
        "sys_enc": "UTF-8",
        "sys_lang": "en_US"
    },
    "network_config": {},
    "ntp": true,
    "packages": [
        "git",
        "vim",
        "neovim",
        "htop",
        "btop",
        "base-devel",
        "wget",
        "curl",
        "firefox",
        "docker",
        "docker-compose"
    ],
    "profile_config": {
        "gfx_driver": "All open-source (default)",
        "greeter": "lightdm",
        "profile": {
            "details": [
                "KDE Plasma"
            ],
            "main": "Desktop"
        }
    },
    "services": [
        "docker"
    ],
    "swap": true,
    "timezone": "America/New_York",
    "version": "2.5.6"
}"""
        return config

    def get_arch_install_script(self):
        """Full automated Arch installation script"""

        script = """#!/bin/bash
# Debo's Automated Arch Linux Installation Script
# BTW, I use Arch! 🐧

set -e

echo "🐧 Debo's Arch Linux Installation - Let's do this!"

# Verify boot mode (UEFI)
if [ ! -d /sys/firmware/efi/efivars ]; then
    echo "⚠️  Not booted in UEFI mode. This script assumes UEFI."
    read -p "Continue anyway? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Set up clock
timedatectl set-ntp true

# Partition the disk
echo "Available disks:"
lsblk
read -p "Enter disk to install to (e.g., /dev/sda): " DISK

echo "⚠️  This will ERASE $DISK completely!"
read -p "Continue? (yes/NO) " -r
if [ "$REPLY" != "yes" ]; then
    exit 1
fi

# Create partitions
parted $DISK --script mklabel gpt
parted $DISK --script mkpart ESP fat32 1MiB 513MiB
parted $DISK --script set 1 boot on
parted $DISK --script mkpart primary btrfs 513MiB 100%

# Format partitions
mkfs.fat -F32 ${DISK}1
mkfs.btrfs -f ${DISK}2

# Mount filesystem with Btrfs subvolumes
mount ${DISK}2 /mnt
btrfs subvolume create /mnt/@
btrfs subvolume create /mnt/@home
btrfs subvolume create /mnt/@snapshots
umount /mnt

mount -o noatime,compress=zstd,subvol=@ ${DISK}2 /mnt
mkdir -p /mnt/{boot,home,.snapshots}
mount -o noatime,compress=zstd,subvol=@home ${DISK}2 /mnt/home
mount -o noatime,compress=zstd,subvol=@snapshots ${DISK}2 /mnt/.snapshots
mount ${DISK}1 /mnt/boot

# Install base system
pacstrap /mnt base base-devel linux linux-firmware linux-lts \\
    btrfs-progs grub efibootmgr \\
    networkmanager vim neovim git

# Generate fstab
genfstab -U /mnt >> /mnt/etc/fstab

# Chroot and configure
arch-chroot /mnt /bin/bash <<EOF

# Set timezone
ln -sf /usr/share/zoneinfo/America/New_York /etc/localtime
hwclock --systohc

# Localization
echo "en_US.UTF-8 UTF-8" >> /etc/locale.gen
locale-gen
echo "LANG=en_US.UTF-8" > /etc/locale.conf

# Hostname
echo "debo-arch" > /etc/hostname
cat > /etc/hosts <<HOSTS
127.0.0.1   localhost
::1         localhost
127.0.1.1   debo-arch.localdomain debo-arch
HOSTS

# Root password
echo "Setting root password..."
echo "root:debo123" | chpasswd

# Create user
useradd -m -G wheel,docker -s /bin/bash debo
echo "debo:debo123" | chpasswd

# Enable sudo for wheel group
echo "%wheel ALL=(ALL:ALL) ALL" >> /etc/sudoers

# Install bootloader
grub-install --target=x86_64-efi --efi-directory=/boot --bootloader-id=GRUB
grub-mkconfig -o /boot/grub/grub.cfg

# Enable services
systemctl enable NetworkManager

EOF

echo "✓ Base Arch installation complete!"
echo "⚠️  Remember to change passwords after first boot!"
echo "Run 'umount -R /mnt && reboot' to finish"
"""
        return script

    def post_install_setup(self, distro_id):
        """Post-installation configuration"""

        script = f"""#!/bin/bash
# Debo Post-Install Script for {distro_id.upper()}

echo "🐧 Debo's {distro_id.upper()} Post-Installation Setup"
echo "BTW, you're using Arch! 😎"

# Update system
sudo pacman -Syu --noconfirm

# Install essential packages
sudo pacman -S --noconfirm --needed \\
    git base-devel wget curl \\
    htop btop neofetch \\
    vim neovim \\
    zsh zsh-completions \\
    tmux screen \\
    fzf ripgrep fd bat exa \\
    docker docker-compose \\
    python python-pip \\
    nodejs npm \\
    go rust \\
    openssh

# Enable services
sudo systemctl enable docker
sudo systemctl start docker
sudo usermod -aG docker $USER

# Install yay (AUR helper)
if ! command -v yay &> /dev/null; then
    cd /tmp
    git clone https://aur.archlinux.org/yay.git
    cd yay
    makepkg -si --noconfirm
    cd ~
fi

# Install popular AUR packages
yay -S --noconfirm \\
    visual-studio-code-bin \\
    google-chrome \\
    discord \\
    spotify \\
    sublime-text-4 \\
    nerd-fonts-complete

# Install Oh My Zsh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended

# Install Powerlevel10k theme
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git ~/.oh-my-zsh/custom/themes/powerlevel10k

# Gaming setup
if [ "{distro_id}" = "manjaro" ] || [ "{distro_id}" = "garuda" ]; then
    echo "Installing gaming packages..."
    sudo pacman -S --noconfirm --needed \\
        steam \\
        lutris \\
        wine-staging \\
        gamemode \\
        lib32-gamemode \\
        mangohud \\
        lib32-mangohud
fi

# Performance tuning
echo "vm.swappiness=10" | sudo tee -a /etc/sysctl.conf
echo "vm.vfs_cache_pressure=50" | sudo tee -a /etc/sysctl.conf
sudo sysctl -p

# Enable periodic TRIM for SSD
sudo systemctl enable fstrim.timer

# Install timeshift for system snapshots
yay -S --noconfirm timeshift

echo "✓ Debo's Arch setup complete!"
echo "✓ Recommended: Run 'chsh -s /bin/zsh' to set Zsh as default shell"
echo "✓ Log out and back in for group changes to take effect"
"""
        return script

    def get_gaming_setup(self):
        """Gaming-optimized Arch setup"""
        script = """#!/bin/bash
# Debo's Ultimate Arch Linux Gaming Setup

echo "🎮 Debo's Gaming Setup - Let's game on Linux!"

# Install gaming essentials
sudo pacman -S --noconfirm --needed \\
    steam \\
    lutris \\
    wine-staging \\
    winetricks \\
    wine-mono \\
    wine-gecko \\
    gamemode \\
    lib32-gamemode \\
    mangohud \\
    lib32-mangohud \\
    goverlay \\
    lib32-mesa \\
    lib32-vulkan-icd-loader \\
    lib32-nvidia-utils \\
    proton-ge-custom

# Install ProtonUp-Qt for easy Proton management
yay -S --noconfirm protonup-qt

# Install game launchers
yay -S --noconfirm \\
    heroic-games-launcher-bin \\
    bottles

# Install Discord for gaming communication
yay -S --noconfirm discord

# Performance tweaks for gaming
echo "# Gaming Performance Tweaks" | sudo tee -a /etc/sysctl.conf
echo "vm.swappiness=10" | sudo tee -a /etc/sysctl.conf
echo "vm.vfs_cache_pressure=50" | sudo tee -a /etc/sysctl.conf
echo "fs.file-max=2097152" | sudo tee -a /etc/sysctl.conf
sudo sysctl -p

# Enable gamemode
systemctl --user enable gamemoded
systemctl --user start gamemoded

echo "✓ Gaming setup complete!"
echo "🎮 You're ready to game on Linux!"
"""
        return script

if __name__ == "__main__":
    agent = ArchAgent()
    print(f"Arch Family Agent initialized")
    print(f"Package Manager: {agent.package_manager}")
    print("BTW, I use Arch! 😎")
