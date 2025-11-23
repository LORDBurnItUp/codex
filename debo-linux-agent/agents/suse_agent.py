#!/usr/bin/env python3
"""
Debo - SUSE Family Installation Agent
Handles: openSUSE (Leap & Tumbleweed), SUSE Linux Enterprise
"""

import subprocess
import os

class SUSEAgent:
    """Agent specialized in SUSE-based distributions"""

    def __init__(self):
        self.family = "SUSE"
        self.package_manager = "Zypper"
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
        """Download ISO for SUSE-based distro"""
        os.makedirs(download_path, exist_ok=True)

        iso_urls = {
            "opensuse-leap": "https://download.opensuse.org/distribution/leap/15.5/iso/openSUSE-Leap-15.5-DVD-x86_64-Media.iso",
            "opensuse-tumbleweed": "https://download.opensuse.org/tumbleweed/iso/openSUSE-Tumbleweed-DVD-x86_64-Current.iso",
            "suse": "https://www.suse.com/download/"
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

    def get_autoyast_config(self, variant="leap"):
        """Generate AutoYaST configuration for automated installation"""

        config = f"""<?xml version="1.0"?>
<!DOCTYPE profile>
<!-- Debo's AutoYaST Configuration for openSUSE {variant} -->
<profile xmlns="http://www.suse.com/1.0/yast2ns" xmlns:config="http://www.suse.com/1.0/configns">

  <general>
    <mode>
      <confirm config:type="boolean">false</confirm>
      <final_reboot config:type="boolean">true</final_reboot>
    </mode>
  </general>

  <networking>
    <keep_install_network config:type="boolean">true</keep_install_network>
    <dns>
      <dhcp_hostname config:type="boolean">true</dhcp_hostname>
    </dns>
    <interfaces config:type="list">
      <interface>
        <bootproto>dhcp</bootproto>
        <device>eth0</device>
        <startmode>auto</startmode>
      </interface>
    </interfaces>
  </networking>

  <keyboard>
    <keymap>english-us</keymap>
  </keyboard>

  <language>
    <language>en_US</language>
  </language>

  <timezone>
    <hwclock>UTC</hwclock>
    <timezone>America/New_York</timezone>
  </timezone>

  <partitioning config:type="list">
    <drive>
      <device>/dev/sda</device>
      <initialize config:type="boolean">true</initialize>
      <use>all</use>
      <partitions config:type="list">
        <partition>
          <create config:type="boolean">true</create>
          <filesystem config:type="symbol">vfat</filesystem>
          <format config:type="boolean">true</format>
          <mount>/boot/efi</mount>
          <size>512M</size>
        </partition>
        <partition>
          <create config:type="boolean">true</create>
          <filesystem config:type="symbol">btrfs</filesystem>
          <format config:type="boolean">true</format>
          <mount>/</mount>
          <size>max</size>
        </partition>
      </partitions>
    </drive>
  </partitioning>

  <users config:type="list">
    <user>
      <username>root</username>
      <user_password>debo123</user_password>
      <encrypted config:type="boolean">false</encrypted>
    </user>
    <user>
      <username>debo</username>
      <user_password>debo123</user_password>
      <encrypted config:type="boolean">false</encrypted>
      <home>/home/debo</home>
      <shell>/bin/bash</shell>
    </user>
  </users>

  <software>
    <install_recommended config:type="boolean">true</install_recommended>
    <patterns config:type="list">
      <pattern>base</pattern>
      <pattern>enhanced_base</pattern>
      <pattern>yast2_basis</pattern>
      <pattern>devel_basis</pattern>
      <pattern>kde</pattern>
    </patterns>
    <packages config:type="list">
      <package>git</package>
      <package>vim</package>
      <package>docker</package>
      <package>docker-compose</package>
      <package>python3</package>
      <package>python3-pip</package>
      <package>nodejs</package>
      <package>go</package>
    </packages>
  </software>

  <services-manager>
    <default_target>graphical</default_target>
    <services>
      <enable config:type="list">
        <service>sshd</service>
        <service>docker</service>
      </enable>
    </services>
  </services-manager>

  <firewall>
    <enable_firewall config:type="boolean">true</enable_firewall>
    <start_firewall config:type="boolean">true</start_firewall>
    <FW_SERVICES_EXT_TCP>ssh</FW_SERVICES_EXT_TCP>
  </firewall>

  <scripts>
    <post-scripts config:type="list">
      <script>
        <filename>debo-post-install.sh</filename>
        <interpreter>shell</interpreter>
        <source><![CDATA[
#!/bin/bash
# Debo's post-installation script

# Add debo to docker group
usermod -aG docker debo

# Create welcome message
cat > /etc/motd << 'EOF'
╔════════════════════════════════════════╗
║  🐧 Debo's openSUSE Installation  🐧  ║
║   The King of Penguins Welcomes You!   ║
║        Powered by YaST & Zypper        ║
╚════════════════════════════════════════╝
EOF

echo "Debo's setup complete!" >> /var/log/debo-install.log
        ]]></source>
      </script>
    </post-scripts>
  </scripts>

</profile>
"""
        return config

    def post_install_setup(self, variant="leap"):
        """Post-installation configuration"""

        script = f"""#!/bin/bash
# Debo Post-Install Script for openSUSE {variant}

echo "🐧 Debo's openSUSE {variant} Post-Installation Setup"

# Update system
sudo zypper refresh
sudo zypper update -y

# Add Packman repository (multimedia codecs)
sudo zypper addrepo -cfp 90 'https://ftp.gwdg.de/pub/linux/misc/packman/suse/openSUSE_Leap_$releasever/' packman
sudo zypper refresh

# Install multimedia codecs
sudo zypper install -y --from packman \\
    ffmpeg \\
    gstreamer-plugins-{good,bad,ugly,libav} \\
    libavcodec-full \\
    vlc

# Install development tools
sudo zypper install -y \\
    -t pattern devel_basis \\
    -t pattern devel_C_C++ \\
    -t pattern devel_python3

sudo zypper install -y \\
    git gh \\
    vim neovim \\
    htop btop \\
    docker docker-compose \\
    python3 python3-pip \\
    nodejs npm \\
    go rust cargo \\
    cmake ninja \\
    zsh \\
    fzf ripgrep fd bat

# Enable and start Docker
sudo systemctl enable docker
sudo systemctl start docker
sudo usermod -aG docker $USER

# Install VS Code
sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
sudo zypper addrepo https://packages.microsoft.com/yumrepos/vscode vscode
sudo zypper refresh
sudo zypper install -y code

# Configure firewall
sudo firewall-cmd --permanent --add-service=ssh
sudo firewall-cmd --reload

# Performance tuning
echo "vm.swappiness=10" | sudo tee -a /etc/sysctl.conf
sudo sysctl -p

# Install Oh My Zsh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended

# YaST is already installed - it's openSUSE's superpower!
echo "💡 Pro tip: Use 'sudo yast' for system configuration GUI"
echo "💡 Use 'zypper se <package>' to search for packages"

echo "✓ Debo's openSUSE setup complete!"
"""
        return script

    def setup_yast_guide(self):
        """YaST configuration guide"""
        guide = """
╔═══════════════════════════════════════════════════════════════╗
║              🐧 Debo's YaST Quick Reference 🐧               ║
╚═══════════════════════════════════════════════════════════════╝

YaST (Yet another Setup Tool) is openSUSE's powerful configuration tool.

Launch YaST:
  - GUI: sudo yast
  - Text mode: sudo yast --ncurses

Common YaST modules:

  Software Management:
    sudo yast2 sw_single        # Software installation
    sudo yast2 repositories     # Manage repositories

  System Configuration:
    sudo yast2 network          # Network configuration
    sudo yast2 firewall         # Firewall settings
    sudo yast2 users            # User management
    sudo yast2 timezone         # Time zone settings

  Hardware:
    sudo yast2 bootloader       # GRUB configuration
    sudo yast2 printer          # Printer setup
    sudo yast2 sound            # Sound configuration

  Services:
    sudo yast2 services-manager # Systemd services

Zypper Quick Reference:

  Search:       zypper se <package>
  Install:      sudo zypper in <package>
  Remove:       sudo zypper rm <package>
  Update:       sudo zypper up
  Upgrade:      sudo zypper dup  # For Tumbleweed
  Repos:        zypper lr -u
  Info:         zypper if <package>

Debo says: YaST is like a Swiss Army knife for Linux! 🔧
"""
        return guide

if __name__ == "__main__":
    agent = SUSEAgent()
    print(f"SUSE Family Agent initialized")
    print(f"Package Manager: {agent.package_manager}")
