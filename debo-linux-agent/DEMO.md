# 🐧 Debo Demo - Quick Tour

## What You'll See

This demo showcases Debo's capabilities without requiring any cloud credentials or actual installations.

## Quick Demo

### 1. See the Epic Banner

```bash
python3 utils/banner.py
```

You'll see Debo, the King of Penguins, in all his glory! 👑

### 2. List All Distributions

```bash
python3 main.py --list
```

Browse 25+ Linux distributions from 1993 to present, organized by year.

### 3. Generate a Post-Install Script

```python
python3 << 'EOF'
from agents.debian_agent import DebianAgent

agent = DebianAgent()
script = agent.post_install_setup("ubuntu")

with open("demo_ubuntu_setup.sh", "w") as f:
    f.write(script)

import os
os.chmod("demo_ubuntu_setup.sh", 0o755)

print("✓ Generated: demo_ubuntu_setup.sh")
print("✓ This script would set up a complete Ubuntu development environment!")
EOF
```

### 4. View Distribution Details

```python
python3 << 'EOF'
import json

with open("distros/distro_db.json") as f:
    db = json.load(f)

# Show first 5 distributions
for distro in db["distributions"][:5]:
    print(f"\n🐧 {distro['name']} ({distro['year']})")
    print(f"   Family: {distro['family']}")
    print(f"   Difficulty: {distro['difficulty']}")
    print(f"   Description: {distro['description'][:80]}...")
EOF
```

### 5. Generate Cloud Deployment Script

```python
python3 << 'EOF'
from utils.cloud_integrations import CloudIntegration

cloud = CloudIntegration("aws")
script = cloud.get_aws_deployment_script("ubuntu", region="us-east-1")

print("=" * 80)
print("AWS DEPLOYMENT SCRIPT PREVIEW (first 50 lines)")
print("=" * 80)
print("\n".join(script.split("\n")[:50]))
print("\n... (full script available)")
print("\n✓ This script would deploy Ubuntu to AWS EC2 automatically!")
EOF
```

### 6. See Gentoo Installation Guide

```python
python3 << 'EOF'
from agents.independent_agent import IndependentAgent

agent = IndependentAgent()
guide = agent.get_gentoo_install_guide()

print(guide[:1500])  # First part of the comprehensive guide
print("\n... (full guide continues with all installation steps)")
EOF
```

### 7. Interactive Mode (Limited Demo)

```bash
# Run interactive mode
python3 main.py

# You can:
# - Browse distributions (Option 1)
# - Get recommendations (Option 2)
# - View distribution info (Option 3, then select family and distro)
# - Generate configs (Option 3 → select distro → option 4 or 5)
# - View About info (Option 7)
```

## Sample Output

### Distribution List Sample

```
━━━ 1993 ━━━

🐧 Slackware (1993)
   Family: Independent
   Description: The oldest surviving Linux distribution...
   Best For:
      ▸ Learning Linux internals and system administration
      ▸ Users who want complete control over their system

🐧 Debian (1993)
   Family: Debian
   Description: The universal operating system...
   Best For:
      ▸ Servers requiring maximum stability and security
      ▸ Development environments

━━━ 2004 ━━━

🐧 Ubuntu (2004)
   Family: Debian
   Description: The most popular Linux desktop distro...
```

### Recommendation Sample

```
🎯 DEBO'S RECOMMENDATIONS FOR YOU

#1 - Pop!_OS
   Family: Debian
   Difficulty: Beginner
   Why Debo recommends it: Optimized for developers with excellent tools
   Website: https://pop.system76.com/

#2 - Ubuntu
   Family: Debian
   Difficulty: Beginner
   Why Debo recommends it: Most documentation assumes Ubuntu

#3 - Fedora
   Family: Red Hat
   Difficulty: Intermediate
   Why Debo recommends it: Cutting-edge development tools
```

## What Debo Can Do (Full Version)

With cloud credentials configured:

✅ **Download ISOs** - Any of 25+ distributions
✅ **Create Bootable USB** - Automated USB creation
✅ **Deploy to Cloud** - AWS, Azure, GCP, DigitalOcean
✅ **Generate Configs** - Preseed, Kickstart, AutoYaST, etc.
✅ **Post-Install Scripts** - Complete system setup automation
✅ **VM Configurations** - VirtualBox and QEMU configs
✅ **Terraform IaC** - Infrastructure as code templates

## Next Steps

1. **Read the README** - Full documentation
   ```bash
   cat README.md
   ```

2. **Check Examples** - Practical use cases
   ```bash
   cat EXAMPLES.md
   ```

3. **Run Quick Start** - Full setup
   ```bash
   ./quick-start.sh
   ```

4. **Configure Cloud** - For deployments
   ```bash
   cp config/api_keys.example.json config/api_keys.json
   # Edit with your credentials
   ```

## Try It Yourself!

```bash
# Clone the repo
git clone <repo-url>
cd debo-linux-agent

# Run the demo
./quick-start.sh

# Or just:
python3 main.py
```

---

🐧 **Debo says:** "Welcome to the wonderful world of Linux! Let me be your guide!" 👑
