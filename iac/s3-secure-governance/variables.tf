variable "aws_region" {
  description = "AWS region for the governed S3 buckets."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Short project identifier for tagging and naming."
  type        = string
  default     = "aws-labs"
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "dev"
}

variable "bucket_name" {
  description = "Optional globally unique S3 bucket name. Leave empty to auto-generate using project, environment, and AWS Account ID."
  type        = string
  default     = ""
}
