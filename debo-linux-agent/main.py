#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                          DEBO - LINUX INSTALLATION KING                       ║
║                        The Ultimate Linux Installation Agent                  ║
║                                                                               ║
║  Created by: The Penguin King himself                                         ║
║  Purpose: Making Linux installation automatic, educational, and awesome!      ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

import sys
import os
import json
import argparse
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.banner import (
    print_debo_banner, print_section_header, print_distro_info,
    print_success, print_error, print_warning, print_info, print_loading,
    Colors
)
from agents.debian_agent import DebianAgent
from agents.redhat_agent import RedHatAgent
from agents.arch_agent import ArchAgent
from agents.suse_agent import SUSEAgent
from agents.independent_agent import IndependentAgent
from utils.cloud_integrations import CloudIntegration


class DeboLinuxAgent:
    """
    Debo - The King of Penguins
    Main orchestrator for Linux distribution installation automation
    """

    def __init__(self):
        self.version = "1.0.0"
        self.distro_db_path = Path(__file__).parent / "distros" / "distro_db.json"
        self.distro_db = self.load_distro_database()

        # Initialize family agents
        self.agents = {
            "Debian": DebianAgent(),
            "Red Hat": RedHatAgent(),
            "Arch": ArchAgent(),
            "SUSE": SUSEAgent(),
            "Independent": IndependentAgent()
        }

    def load_distro_database(self):
        """Load distribution database"""
        try:
            with open(self.distro_db_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print_error(f"Distribution database not found at {self.distro_db_path}")
            sys.exit(1)

    def display_main_menu(self):
        """Display main menu"""
        print_debo_banner()

        print(f"{Colors.CYAN}{Colors.BOLD}MAIN MENU:{Colors.END}")
        print(f"\n{Colors.YELLOW}1.{Colors.END} 📚 Browse Linux Distributions (by year)")
        print(f"{Colors.YELLOW}2.{Colors.END} 🎯 Get Distribution Recommendation")
        print(f"{Colors.YELLOW}3.{Colors.END} 💿 Download & Install Distribution")
        print(f"{Colors.YELLOW}4.{Colors.END} ☁️  Deploy to Cloud (AWS/Azure/GCP)")
        print(f"{Colors.YELLOW}5.{Colors.END} 🔧 Create Bootable USB")
        print(f"{Colors.YELLOW}6.{Colors.END} 📖 Learning Resources")
        print(f"{Colors.YELLOW}7.{Colors.END} ❓ About Debo")
        print(f"{Colors.YELLOW}8.{Colors.END} 🚪 Exit")
        print()

    def browse_distributions(self):
        """Browse all distributions sorted by year"""
        print_section_header("📚 LINUX DISTRIBUTIONS (1993 - Present)")

        distributions = self.distro_db["distributions"]
        sorted_distros = sorted(distributions, key=lambda x: x["year"])

        current_year = None
        for distro in sorted_distros:
            if distro["year"] != current_year:
                current_year = distro["year"]
                print(f"\n{Colors.MAGENTA}{Colors.BOLD}━━━ {current_year} ━━━{Colors.END}\n")

            print_distro_info(
                distro["name"],
                distro["year"],
                distro["family"],
                distro["description"],
                distro["use_cases"]
            )

        print(f"\n{Colors.GREEN}Total distributions: {len(distributions)}{Colors.END}")
        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")

    def get_recommendation(self):
        """Interactive distribution recommendation"""
        print_section_header("🎯 DISTRIBUTION RECOMMENDATION WIZARD")

        print(f"{Colors.CYAN}Let me help you find the perfect Linux distribution!{Colors.END}\n")

        # Question 1: Experience level
        print(f"{Colors.YELLOW}1. What's your Linux experience level?{Colors.END}")
        print("   a) Complete beginner")
        print("   b) Some experience")
        print("   c) Advanced user")
        print("   d) Expert/System administrator")
        experience = input(f"\n{Colors.CYAN}Your choice (a/b/c/d): {Colors.END}").lower()

        # Question 2: Primary use case
        print(f"\n{Colors.YELLOW}2. Primary use case?{Colors.END}")
        print("   a) Desktop/General use")
        print("   b) Development/Programming")
        print("   c) Server/Production")
        print("   d) Gaming")
        print("   e) Security/Penetration testing")
        print("   f) Learning Linux internals")
        use_case = input(f"\n{Colors.CYAN}Your choice (a/b/c/d/e/f): {Colors.END}").lower()

        # Question 3: Philosophy
        print(f"\n{Colors.YELLOW}3. What matters most to you?{Colors.END}")
        print("   a) Stability and reliability")
        print("   b) Latest software and features")
        print("   c) Customization and control")
        print("   d) Ease of use")
        philosophy = input(f"\n{Colors.CYAN}Your choice (a/b/c/d): {Colors.END}").lower()

        # Generate recommendation
        recommendations = self._generate_recommendations(experience, use_case, philosophy)

        print_section_header("🐧 DEBO'S RECOMMENDATIONS FOR YOU")

        for i, rec in enumerate(recommendations, 1):
            distro = rec["distro"]
            reason = rec["reason"]

            print(f"{Colors.GREEN}{Colors.BOLD}#{i} - {distro['name']}{Colors.END}")
            print(f"{Colors.BLUE}   Family:{Colors.END} {distro['family']}")
            print(f"{Colors.BLUE}   Difficulty:{Colors.END} {distro['difficulty']}")
            print(f"{Colors.BLUE}   Why Debo recommends it:{Colors.END} {reason}")
            print(f"{Colors.BLUE}   Website:{Colors.END} {distro['website']}")
            print()

        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")

    def _generate_recommendations(self, experience, use_case, philosophy):
        """Generate distribution recommendations based on answers"""
        distributions = self.distro_db["distributions"]
        recommendations = []

        # Beginner recommendations
        if experience == 'a':
            if use_case == 'a':  # Desktop
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "mint"),
                    "reason": "Linux Mint is the most beginner-friendly distro with a familiar Windows-like interface."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "ubuntu"),
                    "reason": "Ubuntu has the largest community, tons of tutorials, and great hardware support."
                })
            elif use_case == 'b':  # Development
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "popos"),
                    "reason": "Pop!_OS is optimized for developers with excellent tools out of the box."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "ubuntu"),
                    "reason": "Ubuntu is the standard for development, most documentation assumes Ubuntu."
                })
            elif use_case == 'd':  # Gaming
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "popos"),
                    "reason": "Pop!_OS has the best NVIDIA support and gaming performance out of the box."
                })

        # Intermediate recommendations
        elif experience == 'b':
            if use_case == 'b':  # Development
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "fedora"),
                    "reason": "Fedora has cutting-edge development tools and is Red Hat's innovation lab."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "manjaro"),
                    "reason": "Manjaro gives you access to the latest software with the AUR package repository."
                })
            elif use_case == 'c':  # Server
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "debian"),
                    "reason": "Debian is rock-solid stable, perfect for servers that need to just work."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "rocky"),
                    "reason": "Rocky Linux is RHEL-compatible, great for enterprise environments."
                })

        # Advanced recommendations
        elif experience == 'c':
            if use_case == 'f':  # Learning
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "arch"),
                    "reason": "Arch will teach you everything about Linux. The Arch Wiki is legendary."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "gentoo"),
                    "reason": "Gentoo teaches you Linux at the deepest level. You compile everything from source."
                })
            elif use_case == 'd':  # Gaming
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "garuda"),
                    "reason": "Garuda is performance-tuned for gaming with all optimizations pre-configured."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "manjaro"),
                    "reason": "Manjaro rolling release ensures latest drivers and game compatibility."
                })
            elif use_case == 'e':  # Security
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "kali"),
                    "reason": "Kali Linux is THE penetration testing distribution with 600+ security tools."
                })

        # Expert recommendations
        elif experience == 'd':
            if use_case == 'c':  # Server
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "debian"),
                    "reason": "Debian stable is used by professionals worldwide for critical servers."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "rhel"),
                    "reason": "RHEL is the gold standard for enterprise production environments."
                })
            elif use_case == 'f':  # Learning
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "nixos"),
                    "reason": "NixOS will blow your mind with declarative, reproducible system configuration."
                })
                recommendations.append({
                    "distro": next(d for d in distributions if d["id"] == "gentoo"),
                    "reason": "Gentoo offers maximum control and optimization possibilities."
                })

        # Default fallback
        if not recommendations:
            recommendations.append({
                "distro": next(d for d in distributions if d["id"] == "ubuntu"),
                "reason": "Ubuntu is a safe, reliable choice for almost any use case."
            })
            recommendations.append({
                "distro": next(d for d in distributions if d["id"] == "fedora"),
                "reason": "Fedora balances cutting-edge software with stability."
            })

        # Limit to top 3
        return recommendations[:3]

    def download_and_install(self):
        """Download and install distribution"""
        print_section_header("💿 DOWNLOAD & INSTALL DISTRIBUTION")

        # Show distributions by family
        print(f"{Colors.CYAN}Select a distribution family:{Colors.END}\n")
        families = list(self.agents.keys())
        for i, family in enumerate(families, 1):
            print(f"{Colors.YELLOW}{i}.{Colors.END} {family}")

        try:
            choice = int(input(f"\n{Colors.CYAN}Your choice (1-{len(families)}): {Colors.END}"))
            if 1 <= choice <= len(families):
                selected_family = families[choice - 1]
                self._show_family_distributions(selected_family)
            else:
                print_error("Invalid choice!")
        except ValueError:
            print_error("Invalid input!")

        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")

    def _show_family_distributions(self, family):
        """Show distributions for a specific family"""
        distros = [d for d in self.distro_db["distributions"] if d["family"] == family]

        print(f"\n{Colors.GREEN}{Colors.BOLD}{family} Family Distributions:{Colors.END}\n")

        for i, distro in enumerate(distros, 1):
            print(f"{Colors.YELLOW}{i}.{Colors.END} {distro['name']} ({distro['year']}) - {distro['difficulty']}")

        try:
            choice = int(input(f"\n{Colors.CYAN}Select distribution (1-{len(distros)}, 0 to cancel): {Colors.END}"))
            if choice == 0:
                return
            if 1 <= choice <= len(distros):
                selected_distro = distros[choice - 1]
                self._handle_installation(selected_distro, family)
            else:
                print_error("Invalid choice!")
        except ValueError:
            print_error("Invalid input!")

    def _handle_installation(self, distro, family):
        """Handle distribution installation"""
        print_section_header(f"Installing {distro['name']}")

        print_distro_info(
            distro["name"],
            distro["year"],
            distro["family"],
            distro["description"],
            distro["use_cases"]
        )

        print(f"\n{Colors.CYAN}Installation options:{Colors.END}\n")
        print(f"{Colors.YELLOW}1.{Colors.END} Download ISO only")
        print(f"{Colors.YELLOW}2.{Colors.END} Download ISO + Create Bootable USB")
        print(f"{Colors.YELLOW}3.{Colors.END} Generate VM Configuration")
        print(f"{Colors.YELLOW}4.{Colors.END} Generate Automated Installation Config")
        print(f"{Colors.YELLOW}5.{Colors.END} Generate Post-Installation Script")
        print(f"{Colors.YELLOW}6.{Colors.END} Back")

        try:
            choice = int(input(f"\n{Colors.CYAN}Your choice: {Colors.END}"))

            agent = self.agents[family]

            if choice == 1:
                print_loading(f"Downloading {distro['name']} ISO")
                iso_path = agent.download_iso(distro["id"])
                if iso_path:
                    print_success(f"ISO downloaded to: {iso_path}")
                else:
                    print_error("Download failed")

            elif choice == 2:
                print_loading(f"Downloading {distro['name']} ISO")
                iso_path = agent.download_iso(distro["id"])
                if iso_path:
                    print_success(f"ISO downloaded to: {iso_path}")
                    device = input(f"\n{Colors.CYAN}USB device path (e.g., /dev/sdb): {Colors.END}")
                    agent.create_bootable_usb(iso_path, device)
                else:
                    print_error("Download failed")

            elif choice == 3:
                configs = agent.create_vm_config(distro["name"], f"/path/to/{distro['id']}.iso")
                print(f"\n{Colors.GREEN}VirtualBox Configuration:{Colors.END}")
                print(configs["virtualbox"])
                print(f"\n{Colors.GREEN}QEMU Configuration:{Colors.END}")
                print(configs["qemu"])

            elif choice == 4:
                if hasattr(agent, 'get_automated_install_script'):
                    config = agent.get_automated_install_script(distro["id"])
                    print(f"\n{Colors.GREEN}Automated Installation Configuration:{Colors.END}")
                    print(config)

                    save = input(f"\n{Colors.CYAN}Save to file? (y/n): {Colors.END}")
                    if save.lower() == 'y':
                        filename = f"{distro['id']}_autoinstall.cfg"
                        with open(filename, 'w') as f:
                            f.write(config)
                        print_success(f"Saved to {filename}")
                else:
                    print_warning("Automated installation config not available for this distro")

            elif choice == 5:
                script = agent.post_install_setup(distro["id"])
                print(f"\n{Colors.GREEN}Post-Installation Script:{Colors.END}")
                print(script)

                save = input(f"\n{Colors.CYAN}Save to file? (y/n): {Colors.END}")
                if save.lower() == 'y':
                    filename = f"{distro['id']}_post_install.sh"
                    with open(filename, 'w') as f:
                        f.write(script)
                    os.chmod(filename, 0o755)
                    print_success(f"Saved to {filename}")

        except ValueError:
            print_error("Invalid input!")

    def cloud_deployment(self):
        """Cloud deployment wizard"""
        print_section_header("☁️  CLOUD DEPLOYMENT")

        print(f"{Colors.CYAN}Select cloud provider:{Colors.END}\n")
        providers = ["AWS", "Azure", "GCP", "DigitalOcean"]
        for i, provider in enumerate(providers, 1):
            print(f"{Colors.YELLOW}{i}.{Colors.END} {provider}")

        try:
            choice = int(input(f"\n{Colors.CYAN}Your choice (1-{len(providers)}): {Colors.END}"))
            if 1 <= choice <= len(providers):
                provider = providers[choice - 1].lower().replace("ocean", "ocean")

                # Select distribution
                print(f"\n{Colors.CYAN}Select distribution:{Colors.END}")
                common_distros = ["ubuntu", "debian", "fedora", "rocky", "alma"]
                for i, distro in enumerate(common_distros, 1):
                    print(f"{Colors.YELLOW}{i}.{Colors.END} {distro.capitalize()}")

                distro_choice = int(input(f"\n{Colors.CYAN}Your choice: {Colors.END}"))
                if 1 <= distro_choice <= len(common_distros):
                    distro = common_distros[distro_choice - 1]

                    cloud = CloudIntegration(provider)

                    if provider == "aws":
                        script = cloud.get_aws_deployment_script(distro)
                    elif provider == "azure":
                        script = cloud.get_azure_deployment_script(distro)
                    elif provider == "gcp":
                        script = cloud.get_gcp_deployment_script(distro)
                    elif provider == "digitalocean":
                        script = cloud.get_digitalocean_deployment_script(distro)

                    print(f"\n{Colors.GREEN}Deployment Script:{Colors.END}")
                    print(script[:500] + "..." if len(script) > 500 else script)

                    save = input(f"\n{Colors.CYAN}Save deployment script? (y/n): {Colors.END}")
                    if save.lower() == 'y':
                        filename = f"deploy_{distro}_{provider}.sh"
                        with open(filename, 'w') as f:
                            f.write(script)
                        os.chmod(filename, 0o755)
                        print_success(f"Saved to {filename}")
                        print_info(f"Run: ./{filename} to deploy!")

        except (ValueError, IndexError):
            print_error("Invalid input!")

        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")

    def about_debo(self):
        """About Debo"""
        print_section_header("❓ ABOUT DEBO")

        about_text = f"""
{Colors.GREEN}{Colors.BOLD}Debo - The King of Penguins{Colors.END}
{Colors.CYAN}Version {self.version}{Colors.END}

{Colors.YELLOW}Mission:{Colors.END}
To make Linux installation accessible, automated, and educational for everyone!

{Colors.YELLOW}Features:{Colors.END}
✓ 25+ Linux distributions supported (1993 to present)
✓ Intelligent distribution recommendations
✓ Automated installation configurations
✓ Cloud deployment automation (AWS, Azure, GCP, DO)
✓ Bootable USB creation
✓ Post-installation optimization scripts
✓ Educational resources and explanations

{Colors.YELLOW}Philosophy:{Colors.END}
Linux can be intimidating, but it doesn't have to be. Debo explains each
distribution, helps you choose the right one, and automates the tedious parts
while teaching you what's happening under the hood.

{Colors.YELLOW}Created by:{Colors.END}
The Penguin King himself, for the community! 🐧👑

{Colors.YELLOW}Support:{Colors.END}
Found a bug? Want a feature? Contributions welcome!
"""
        print(about_text)
        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")

    def run(self):
        """Main application loop"""
        while True:
            self.display_main_menu()

            try:
                choice = input(f"{Colors.CYAN}Enter your choice (1-8): {Colors.END}")

                if choice == '1':
                    self.browse_distributions()
                elif choice == '2':
                    self.get_recommendation()
                elif choice == '3':
                    self.download_and_install()
                elif choice == '4':
                    self.cloud_deployment()
                elif choice == '5':
                    print_warning("Bootable USB creation requires running specific agent methods")
                    input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")
                elif choice == '6':
                    print_info("Learning resources coming soon!")
                    input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")
                elif choice == '7':
                    self.about_debo()
                elif choice == '8':
                    print(f"\n{Colors.GREEN}Thanks for using Debo! May the Penguin be with you! 🐧{Colors.END}\n")
                    sys.exit(0)
                else:
                    print_error("Invalid choice! Please enter 1-8")
                    input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")

            except KeyboardInterrupt:
                print(f"\n\n{Colors.YELLOW}Interrupted by user{Colors.END}")
                print(f"{Colors.GREEN}Goodbye! 🐧{Colors.END}\n")
                sys.exit(0)
            except Exception as e:
                print_error(f"An error occurred: {e}")
                input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")


def main():
    """Entry point"""
    parser = argparse.ArgumentParser(
        description="Debo - The King of Penguins Linux Installation Agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Interactive mode
  python main.py --list             # List all distributions
  python main.py --recommend        # Get recommendation
        """
    )

    parser.add_argument('--version', action='version', version='Debo 1.0.0')
    parser.add_argument('--list', action='store_true', help='List all distributions')
    parser.add_argument('--recommend', action='store_true', help='Get distribution recommendation')

    args = parser.parse_args()

    agent = DeboLinuxAgent()

    if args.list:
        agent.browse_distributions()
    elif args.recommend:
        agent.get_recommendation()
    else:
        agent.run()


if __name__ == "__main__":
    main()
