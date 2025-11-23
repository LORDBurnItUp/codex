#!/usr/bin/env python3
"""
Debo - Cloud Integration Module
Deploy Linux distributions to AWS, Azure, GCP, DigitalOcean, Linode, and more!
"""

import json
import subprocess
import os
from typing import Dict, List, Optional

class CloudIntegration:
    """Cloud deployment integration for various providers"""

    def __init__(self, provider: str):
        self.provider = provider.lower()
        self.supported_providers = ["aws", "azure", "gcp", "digitalocean", "linode", "oracle", "vultr"]

    def check_cli_installed(self) -> bool:
        """Check if required CLI tools are installed"""
        cli_tools = {
            "aws": "aws",
            "azure": "az",
            "gcp": "gcloud",
            "digitalocean": "doctl",
            "linode": "linode-cli",
            "oracle": "oci",
            "vultr": "vultr-cli"
        }

        tool = cli_tools.get(self.provider)
        if not tool:
            return False

        try:
            subprocess.run([tool, "--version"], capture_output=True, check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False

    def get_aws_deployment_script(self, distro: str, region: str = "us-east-1") -> str:
        """Generate AWS EC2 deployment script"""

        ami_mapping = {
            "ubuntu": "ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*",
            "debian": "debian-12-amd64-*",
            "rhel": "RHEL-9*_HVM-*-x86_64-*",
            "fedora": "Fedora-Cloud-Base-39-*.x86_64-*",
            "rocky": "Rocky-9-EC2-Base-*.x86_64-*",
            "alma": "AlmaLinux-9-*-x86_64-*"
        }

        ami_filter = ami_mapping.get(distro, ami_mapping["ubuntu"])

        script = f"""#!/bin/bash
# Debo's AWS EC2 Deployment Script for {distro.capitalize()}

set -e

echo "🐧 Debo deploying {distro.capitalize()} to AWS EC2..."

# Configuration
REGION="{region}"
INSTANCE_TYPE="t3.medium"
KEY_NAME="debo-key"
SECURITY_GROUP="debo-sg"

# Find latest AMI
echo "📥 Finding latest {distro.capitalize()} AMI..."
AMI_ID=$(aws ec2 describe-images \\
    --region $REGION \\
    --filters "Name=name,Values={ami_filter}" \\
              "Name=state,Values=available" \\
    --query 'Images | sort_by(@, &CreationDate) | [-1].ImageId' \\
    --output text)

echo "✓ Found AMI: $AMI_ID"

# Create security group if it doesn't exist
if ! aws ec2 describe-security-groups --region $REGION --group-names $SECURITY_GROUP 2>/dev/null; then
    echo "Creating security group..."
    aws ec2 create-security-group \\
        --region $REGION \\
        --group-name $SECURITY_GROUP \\
        --description "Debo Linux installation security group"

    # Allow SSH
    aws ec2 authorize-security-group-ingress \\
        --region $REGION \\
        --group-name $SECURITY_GROUP \\
        --protocol tcp \\
        --port 22 \\
        --cidr 0.0.0.0/0

    # Allow HTTP/HTTPS
    aws ec2 authorize-security-group-ingress \\
        --region $REGION \\
        --group-name $SECURITY_GROUP \\
        --protocol tcp \\
        --port 80 \\
        --cidr 0.0.0.0/0

    aws ec2 authorize-security-group-ingress \\
        --region $REGION \\
        --group-name $SECURITY_GROUP \\
        --protocol tcp \\
        --port 443 \\
        --cidr 0.0.0.0/0
fi

# Create key pair if it doesn't exist
if ! aws ec2 describe-key-pairs --region $REGION --key-names $KEY_NAME 2>/dev/null; then
    echo "Creating SSH key pair..."
    aws ec2 create-key-pair \\
        --region $REGION \\
        --key-name $KEY_NAME \\
        --query 'KeyMaterial' \\
        --output text > ~/.ssh/debo-key.pem
    chmod 400 ~/.ssh/debo-key.pem
    echo "✓ SSH key saved to ~/.ssh/debo-key.pem"
fi

# Launch instance
echo "🚀 Launching EC2 instance..."
INSTANCE_ID=$(aws ec2 run-instances \\
    --region $REGION \\
    --image-id $AMI_ID \\
    --instance-type $INSTANCE_TYPE \\
    --key-name $KEY_NAME \\
    --security-groups $SECURITY_GROUP \\
    --tag-specifications 'ResourceType=instance,Tags=[{{Key=Name,Value=debo-{distro}}}]' \\
    --query 'Instances[0].InstanceId' \\
    --output text)

echo "✓ Instance launched: $INSTANCE_ID"
echo "⏳ Waiting for instance to be running..."

aws ec2 wait instance-running --region $REGION --instance-ids $INSTANCE_ID

# Get public IP
PUBLIC_IP=$(aws ec2 describe-instances \\
    --region $REGION \\
    --instance-ids $INSTANCE_ID \\
    --query 'Reservations[0].Instances[0].PublicIpAddress' \\
    --output text)

echo "✓ Instance is running!"
echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║          🐧 Debo's AWS Deployment Complete! 🐧           ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Instance ID:  $INSTANCE_ID"
echo "Public IP:    $PUBLIC_IP"
echo "SSH Command:  ssh -i ~/.ssh/debo-key.pem ubuntu@$PUBLIC_IP"
echo ""
echo "⏳ Wait a minute for the instance to finish initialization..."
"""
        return script

    def get_azure_deployment_script(self, distro: str, location: str = "eastus") -> str:
        """Generate Azure VM deployment script"""

        image_mapping = {
            "ubuntu": "Canonical:0001-com-ubuntu-server-jammy:22_04-lts:latest",
            "debian": "Debian:debian-11:11:latest",
            "rhel": "RedHat:RHEL:9_3:latest",
            "fedora": "Fedora:Fedora:39:latest"
        }

        image = image_mapping.get(distro, image_mapping["ubuntu"])

        script = f"""#!/bin/bash
# Debo's Azure VM Deployment Script for {distro.capitalize()}

set -e

echo "🐧 Debo deploying {distro.capitalize()} to Azure..."

# Configuration
RESOURCE_GROUP="debo-rg"
LOCATION="{location}"
VM_NAME="debo-{distro}-vm"
IMAGE="{image}"
SIZE="Standard_B2s"

# Create resource group
echo "Creating resource group..."
az group create \\
    --name $RESOURCE_GROUP \\
    --location $LOCATION

# Create VM
echo "🚀 Creating virtual machine..."
az vm create \\
    --resource-group $RESOURCE_GROUP \\
    --name $VM_NAME \\
    --image $IMAGE \\
    --size $SIZE \\
    --admin-username debo \\
    --generate-ssh-keys \\
    --public-ip-sku Standard

# Open ports
echo "Opening ports..."
az vm open-port \\
    --resource-group $RESOURCE_GROUP \\
    --name $VM_NAME \\
    --port 22 \\
    --priority 1000

az vm open-port \\
    --resource-group $RESOURCE_GROUP \\
    --name $VM_NAME \\
    --port 80 \\
    --priority 1001

az vm open-port \\
    --resource-group $RESOURCE_GROUP \\
    --name $VM_NAME \\
    --port 443 \\
    --priority 1002

# Get public IP
PUBLIC_IP=$(az vm show \\
    --resource-group $RESOURCE_GROUP \\
    --name $VM_NAME \\
    --show-details \\
    --query publicIps \\
    --output tsv)

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║         🐧 Debo's Azure Deployment Complete! 🐧          ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Resource Group: $RESOURCE_GROUP"
echo "VM Name:        $VM_NAME"
echo "Public IP:      $PUBLIC_IP"
echo "SSH Command:    ssh debo@$PUBLIC_IP"
"""
        return script

    def get_gcp_deployment_script(self, distro: str, zone: str = "us-central1-a") -> str:
        """Generate Google Cloud Platform deployment script"""

        image_mapping = {
            "ubuntu": "ubuntu-os-cloud/ubuntu-2204-lts",
            "debian": "debian-cloud/debian-12",
            "rhel": "rhel-cloud/rhel-9",
            "fedora": "fedora-cloud/fedora-cloud-39",
            "rocky": "rocky-linux-cloud/rocky-linux-9"
        }

        image_family = image_mapping.get(distro, image_mapping["ubuntu"])

        script = f"""#!/bin/bash
# Debo's Google Cloud Platform Deployment Script for {distro.capitalize()}

set -e

echo "🐧 Debo deploying {distro.capitalize()} to GCP..."

# Configuration
PROJECT_ID=$(gcloud config get-value project)
INSTANCE_NAME="debo-{distro}-instance"
ZONE="{zone}"
MACHINE_TYPE="e2-medium"
IMAGE_FAMILY="{image_family}"

echo "Project: $PROJECT_ID"
echo "Zone: $ZONE"

# Create instance
echo "🚀 Creating compute instance..."
gcloud compute instances create $INSTANCE_NAME \\
    --zone=$ZONE \\
    --machine-type=$MACHINE_TYPE \\
    --image-family=$(echo $IMAGE_FAMILY | cut -d'/' -f2) \\
    --image-project=$(echo $IMAGE_FAMILY | cut -d'/' -f1) \\
    --boot-disk-size=30GB \\
    --boot-disk-type=pd-standard \\
    --tags=http-server,https-server

# Create firewall rules if they don't exist
if ! gcloud compute firewall-rules describe allow-http 2>/dev/null; then
    gcloud compute firewall-rules create allow-http \\
        --allow=tcp:80 \\
        --target-tags=http-server \\
        --description="Allow HTTP traffic"
fi

if ! gcloud compute firewall-rules describe allow-https 2>/dev/null; then
    gcloud compute firewall-rules create allow-https \\
        --allow=tcp:443 \\
        --target-tags=https-server \\
        --description="Allow HTTPS traffic"
fi

# Get external IP
EXTERNAL_IP=$(gcloud compute instances describe $INSTANCE_NAME \\
    --zone=$ZONE \\
    --format='get(networkInterfaces[0].accessConfigs[0].natIP)')

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║          🐧 Debo's GCP Deployment Complete! 🐧           ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Instance Name:  $INSTANCE_NAME"
echo "External IP:    $EXTERNAL_IP"
echo "SSH Command:    gcloud compute ssh $INSTANCE_NAME --zone=$ZONE"
echo "Or:             ssh -i ~/.ssh/google_compute_engine $EXTERNAL_IP"
"""
        return script

    def get_digitalocean_deployment_script(self, distro: str, region: str = "nyc3") -> str:
        """Generate DigitalOcean droplet deployment script"""

        image_mapping = {
            "ubuntu": "ubuntu-22-04-x64",
            "debian": "debian-12-x64",
            "fedora": "fedora-39-x64",
            "rocky": "rockylinux-9-x64"
        }

        image = image_mapping.get(distro, image_mapping["ubuntu"])

        script = f"""#!/bin/bash
# Debo's DigitalOcean Deployment Script for {distro.capitalize()}

set -e

echo "🐧 Debo deploying {distro.capitalize()} to DigitalOcean..."

# Configuration
DROPLET_NAME="debo-{distro}"
REGION="{region}"
SIZE="s-2vcpu-4gb"
IMAGE="{image}"

# Create SSH key if not exists
if ! doctl compute ssh-key list | grep -q "debo-key"; then
    echo "Creating SSH key..."
    if [ ! -f ~/.ssh/id_rsa.pub ]; then
        ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa -N ""
    fi
    doctl compute ssh-key import debo-key --public-key-file ~/.ssh/id_rsa.pub
fi

# Get SSH key ID
SSH_KEY_ID=$(doctl compute ssh-key list --format ID,Name --no-header | grep "debo-key" | awk '{{print $1}}')

# Create droplet
echo "🚀 Creating droplet..."
DROPLET_ID=$(doctl compute droplet create $DROPLET_NAME \\
    --region $REGION \\
    --size $SIZE \\
    --image $IMAGE \\
    --ssh-keys $SSH_KEY_ID \\
    --format ID \\
    --no-header)

echo "✓ Droplet created: $DROPLET_ID"
echo "⏳ Waiting for droplet to be active..."

sleep 30

# Get droplet IP
DROPLET_IP=$(doctl compute droplet get $DROPLET_ID \\
    --format PublicIPv4 \\
    --no-header)

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║      🐧 Debo's DigitalOcean Deployment Complete! 🐧      ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Droplet ID:     $DROPLET_ID"
echo "Droplet Name:   $DROPLET_NAME"
echo "Public IP:      $DROPLET_IP"
echo "SSH Command:    ssh root@$DROPLET_IP"
"""
        return script

    def get_terraform_config(self, distro: str, provider: str) -> str:
        """Generate Terraform configuration for infrastructure as code"""

        if provider == "aws":
            return f"""# Debo's Terraform Configuration for AWS
# Deploy {distro.capitalize()} on AWS using Infrastructure as Code

terraform {{
  required_providers {{
    aws = {{
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }}
  }}
}}

provider "aws" {{
  region = var.aws_region
}}

variable "aws_region" {{
  description = "AWS region"
  default     = "us-east-1"
}}

data "aws_ami" "{distro}" {{
  most_recent = true
  owners      = ["099720109477"]  # Canonical for Ubuntu

  filter {{
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
  }}

  filter {{
    name   = "virtualization-type"
    values = ["hvm"]
  }}
}}

resource "aws_security_group" "debo_sg" {{
  name        = "debo-{distro}-sg"
  description = "Debo security group for {distro}"

  ingress {{
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  ingress {{
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  ingress {{
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  egress {{
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  tags = {{
    Name = "debo-{distro}-sg"
  }}
}}

resource "aws_instance" "debo_{distro}" {{
  ami           = data.aws_ami.{distro}.id
  instance_type = "t3.medium"
  security_groups = [aws_security_group.debo_sg.name]

  tags = {{
    Name = "debo-{distro}-instance"
  }}

  user_data = file("post-install.sh")
}}

output "instance_id" {{
  value = aws_instance.debo_{distro}.id
}}

output "public_ip" {{
  value = aws_instance.debo_{distro}.public_ip
}}

output "public_dns" {{
  value = aws_instance.debo_{distro}.public_dns
}}
"""

        return "# Terraform config for other providers coming soon!"

if __name__ == "__main__":
    cloud = CloudIntegration("aws")
    print("Cloud Integration Module initialized")
