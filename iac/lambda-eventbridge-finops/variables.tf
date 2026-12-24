variable "aws_region" {
  description = "Primary AWS region where the Lambda and EventBridge rule run."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Short project identifier for tagging."
  type        = string
  default     = "aws-labs"
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "dev"
}

variable "function_name" {
  description = "Name of the FinOps EC2 auto-shutdown Lambda function."
  type        = string
  default     = "ec2-auto-shutdown"
}

variable "target_regions" {
  description = "Comma-separated AWS regions scanned for tagged EC2 instances."
  type        = string
  default     = "us-east-1,us-east-2,sa-east-1"
}

variable "tag_key" {
  description = "Required EC2 tag key to opt an instance into automated shutdown."
  type        = string
  default     = "AutoShutdown"
}

variable "tag_value" {
  description = "Required EC2 tag value to opt an instance into automated shutdown."
  type        = string
  default     = "true"
}

variable "dry_run" {
  description = "When true, logs candidate EC2 instances without calling StopInstances."
  type        = bool
  default     = true
}

variable "schedule_expression" {
  description = "EventBridge cron expression (default: 23:00 UTC / 20:00 BRT Mon-Fri)."
  type        = string
  default     = "cron(0 23 ? * MON-FRI *)"
}
