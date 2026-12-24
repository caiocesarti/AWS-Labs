variable "aws_region" {
  description = "AWS region for the KMS CMK and SSM parameter."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Short project identifier for resource naming."
  type        = string
  default     = "aws-labs"
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "dev"
}
