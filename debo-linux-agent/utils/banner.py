#!/usr/bin/env python3
"""
Debo - The King of Penguins
Linux Installation Agent Banner System
"""

class Colors:
    """ANSI color codes for terminal styling"""
    CYAN = '\033[96m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'
    BLINK = '\033[5m'
    REVERSE = '\033[7m'

def print_debo_banner():
    """Print the epic Debo banner with the penguin king"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}╔═══════════════════════════════════════════════════════════════════════════════════╗
║                                                                                   ║
║            {Colors.YELLOW}████████╗ ███████╗██████╗  ██████╗                                      {Colors.CYAN}║
║            {Colors.YELLOW}██╔═════╝ ██╔════╝██╔══██╗██╔═══██╗                                     {Colors.CYAN}║
║            {Colors.YELLOW}██║  ███╗ █████╗  ██████╔╝██║   ██║                                     {Colors.CYAN}║
║            {Colors.YELLOW}██║   ██║ ██╔══╝  ██╔══██╗██║   ██║                                     {Colors.CYAN}║
║            {Colors.YELLOW}╚██████╔╝ ███████╗██████╔╝╚██████╔╝                                     {Colors.CYAN}║
║            {Colors.YELLOW} ╚═════╝  ╚══════╝╚═════╝  ╚═════╝                                      {Colors.CYAN}║
║                                                                                   ║
║                    {Colors.MAGENTA}👑 KING OF THE PENGUINS - LINUX INSTALLATION MASTER 👑{Colors.CYAN}          ║
║                                                                                   ║
║                              {Colors.BLUE}.88888888:.                                            {Colors.CYAN}║
║                             {Colors.BLUE}88888888.88888.                                         {Colors.CYAN}║
║                           {Colors.BLUE}.8888888888888888.                                        {Colors.CYAN}║
║                           {Colors.BLUE}888888888888888888       {Colors.YELLOW}👑                             {Colors.CYAN}║
║                           {Colors.BLUE}88' {Colors.YELLOW}_`_{Colors.BLUE} `88888888                                        {Colors.CYAN}║
║                           {Colors.BLUE}88 {Colors.YELLOW}|o| |o|{Colors.BLUE} 8888888                                       {Colors.CYAN}║
║                           {Colors.BLUE}88  {Colors.YELLOW}‾ . ‾{Colors.BLUE}  88888888          {Colors.GREEN}I AM DEBO                  {Colors.CYAN}║
║                           {Colors.BLUE}88{Colors.YELLOW}`. ◡ `{Colors.BLUE} 8888888888         {Colors.GREEN}YOUR LINUX GUIDE!           {Colors.CYAN}║
║                         {Colors.BLUE}.88888888888888888888.                                      {Colors.CYAN}║
║                       {Colors.BLUE}.8888888888888888888888.                                     {Colors.CYAN}║
║                      {Colors.BLUE}.888888888888888888888888.                                    {Colors.CYAN}║
║                     {Colors.BLUE}.8888888888888888888888888.                                   {Colors.CYAN}║
║                    {Colors.BLUE}.888888  888888888  888888.                                    {Colors.CYAN}║
║                    {Colors.BLUE}888888   888888888   888888                                    {Colors.CYAN}║
║                    {Colors.BLUE}`88888   888888888   88888'                                    {Colors.CYAN}║
║                     {Colors.BLUE}`888     88888     888'                                       {Colors.CYAN}║
║                                                                                   ║
║         {Colors.GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.CYAN}        ║
║         {Colors.YELLOW}🔥 Automated Linux Installation from 1993 to Present 🔥{Colors.CYAN}                   ║
║         {Colors.GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.CYAN}        ║
║                                                                                   ║
║         {Colors.MAGENTA}► 50+ Distributions Supported  ► AI-Powered Recommendations{Colors.CYAN}             ║
║         {Colors.MAGENTA}► Full Automation             ► Cloud Integration Ready{Colors.CYAN}                 ║
║         {Colors.MAGENTA}► Expert Guidance             ► Post-Install Configuration{Colors.CYAN}              ║
║                                                                                   ║
╚═══════════════════════════════════════════════════════════════════════════════════╝{Colors.END}
"""
    print(banner)

def print_section_header(title):
    """Print a formatted section header"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}{'═' * 85}{Colors.END}")
    print(f"{Colors.YELLOW}{Colors.BOLD}  {title}{Colors.END}")
    print(f"{Colors.CYAN}{Colors.BOLD}{'═' * 85}{Colors.END}\n")

def print_distro_info(name, year, family, description, use_cases):
    """Print formatted distribution information"""
    print(f"{Colors.GREEN}{Colors.BOLD}🐧 {name}{Colors.END} {Colors.CYAN}(Est. {year}){Colors.END}")
    print(f"{Colors.BLUE}   Family:{Colors.END} {family}")
    print(f"{Colors.BLUE}   Description:{Colors.END} {description}")
    print(f"{Colors.BLUE}   Best For:{Colors.END}")
    for use_case in use_cases:
        print(f"      {Colors.YELLOW}▸{Colors.END} {use_case}")
    print()

def print_success(message):
    """Print success message"""
    print(f"{Colors.GREEN}{Colors.BOLD}✓ {message}{Colors.END}")

def print_error(message):
    """Print error message"""
    print(f"{Colors.RED}{Colors.BOLD}✗ {message}{Colors.END}")

def print_warning(message):
    """Print warning message"""
    print(f"{Colors.YELLOW}{Colors.BOLD}⚠ {message}{Colors.END}")

def print_info(message):
    """Print info message"""
    print(f"{Colors.CYAN}{Colors.BOLD}ℹ {message}{Colors.END}")

def print_loading(message):
    """Print loading message"""
    print(f"{Colors.MAGENTA}{Colors.BOLD}⟳ {message}...{Colors.END}")

if __name__ == "__main__":
    print_debo_banner()
