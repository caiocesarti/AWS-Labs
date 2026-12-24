variable "aws_region" {
  description = "AWS region where the VPC resources will be provisioned."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Short project identifier used in resource naming and tags."
  type        = string
  default     = "aws-labs"
}

variable "environment" {
  description = "Target deployment environment (e.g., dev, staging, prod)."
  type        = string
  default     = "dev"
}

variable "vpc_cidr" {
  description = "Primary IPv4 CIDR block for the VPC."
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidrs" {
  description = "CIDR blocks for the two Multi-AZ public subnets (AZs resolved dynamically for the target region)."
  type        = list(string)
  default     = ["10.0.1.0/24", "10.0.2.0/24"]

  validation {
    condition     = length(var.public_subnet_cidrs) == 2
    error_message = "Provide exactly 2 CIDR blocks for Multi-AZ public subnets."
  }
}

variable "private_subnet_cidrs" {
  description = "CIDR blocks for the two Multi-AZ private subnets (AZs resolved dynamically for the target region)."
  type        = list(string)
  default     = ["10.0.11.0/24", "10.0.12.0/24"]

  validation {
    condition     = length(var.private_subnet_cidrs) == 2
    error_message = "Provide exactly 2 CIDR blocks for Multi-AZ private subnets."
  }
}
