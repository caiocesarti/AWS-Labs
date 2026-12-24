terraform {
  required_version = ">= 1.9.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
    archive = {
      source  = "hashicorp/archive"
      version = "~> 2.7"
    }
  }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = var.project_name
      Environment = var.environment
      ManagedBy   = "Terraform"
      Repository  = "caiocesarti/AWS-Labs"
    }
  }
}

data "aws_caller_identity" "current" {}
data "aws_region" "current" {}

# ─── KMS Key for Logs, DLQ & Lambda Environment Variables ────────────────────
data "aws_iam_policy_document" "finops_kms" {
  # checkov:skip=CKV_AWS_109:AWS KMS Key Policies mandate Resource="*" scoped exclusively to the attached CMK.
  # checkov:skip=CKV_AWS_111:AWS KMS Key Policies mandate Resource="*" scoped exclusively to the attached CMK.
  # checkov:skip=CKV_AWS_356:AWS KMS Key Policies mandate Resource="*" scoped exclusively to the attached CMK.
  statement {
    sid       = "EnableAccountRootPermissions"
    effect    = "Allow"
    actions   = ["kms:*"]
    resources = ["*"]

    principals {
      type        = "AWS"
      identifiers = ["arn:aws:iam::${data.aws_caller_identity.current.account_id}:root"]
    }
  }

  statement {
    sid    = "AllowCloudWatchLogsUse"
    effect = "Allow"
    actions = [
      "kms:Encrypt",
      "kms:Decrypt",
      "kms:ReEncrypt*",
      "kms:GenerateDataKey*",
      "kms:DescribeKey"
    ]
    resources = ["*"]

    principals {
      type        = "Service"
      identifiers = ["logs.${data.aws_region.current.region}.amazonaws.com"]
    }

    condition {
      test     = "ArnLike"
      variable = "kms:EncryptionContext:aws:logs:arn"
      values   = ["arn:aws:logs:${data.aws_region.current.region}:${data.aws_caller_identity.current.account_id}:log-group:/aws/lambda/${var.function_name}"]
    }
  }
}

resource "aws_kms_key" "finops" {
  description             = "KMS CMK for EC2 Auto-Shutdown Lambda logs, env vars, and DLQ"
  deletion_window_in_days = 30
  enable_key_rotation     = true
  policy                  = data.aws_iam_policy_document.finops_kms.json
}

# ─── Encrypted CloudWatch Log Group & SQS Dead-Letter Queue ──────────────────
resource "aws_cloudwatch_log_group" "lambda" {
  name              = "/aws/lambda/${var.function_name}"
  retention_in_days = 365
  kms_key_id        = aws_kms_key.finops.arn
}

resource "aws_sqs_queue" "dlq" {
  name                      = "${var.function_name}-dlq"
  kms_master_key_id         = aws_kms_key.finops.arn
  message_retention_seconds = 1209600
}

# ─── Least-Privilege IAM Role (Tag-Scoped EC2 Control) ───────────────────────
data "aws_iam_policy_document" "lambda_assume" {
  statement {
    effect  = "Allow"
    actions = ["sts:AssumeRole"]

    principals {
      type        = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "lambda" {
  name               = "${var.function_name}-role"
  assume_role_policy = data.aws_iam_policy_document.lambda_assume.json
}

data "aws_iam_policy_document" "lambda_policy" {
  # checkov:skip=CKV_AWS_111:DescribeInstances and DescribeRegions require wildcard resource in AWS IAM.
  # checkov:skip=CKV_AWS_356:DescribeInstances and DescribeRegions do not support resource-level ARNs.
  statement {
    sid    = "CloudWatchLogsScoped"
    effect = "Allow"
    actions = [
      "logs:CreateLogStream",
      "logs:PutLogEvents"
    ]
    resources = ["${aws_cloudwatch_log_group.lambda.arn}:*"]
  }

  statement {
    sid       = "SendFailedEventsToDLQ"
    effect    = "Allow"
    actions   = ["sqs:SendMessage"]
    resources = [aws_sqs_queue.dlq.arn]
  }

  statement {
    sid    = "KMSDecryptEnvAndDLQ"
    effect = "Allow"
    actions = [
      "kms:Decrypt",
      "kms:GenerateDataKey"
    ]
    resources = [aws_kms_key.finops.arn]
  }

  statement {
    sid    = "ReadOnlyEC2Discovery"
    effect = "Allow"
    actions = [
      "ec2:DescribeInstances",
      "ec2:DescribeRegions"
    ]
    resources = ["*"]
  }

  statement {
    sid       = "StopTaggedEC2InstancesOnly"
    effect    = "Allow"
    actions   = ["ec2:StopInstances"]
    resources = ["arn:aws:ec2:*:${data.aws_caller_identity.current.account_id}:instance/*"]

    condition {
      test     = "StringEquals"
      variable = "aws:ResourceTag/${var.tag_key}"
      values   = [var.tag_value]
    }
  }
}

resource "aws_iam_role_policy" "lambda" {
  name   = "${var.function_name}-least-privilege"
  role   = aws_iam_role.lambda.id
  policy = data.aws_iam_policy_document.lambda_policy.json
}

# ─── Lambda Package & Function ───────────────────────────────────────────────
data "archive_file" "lambda_zip" {
  type        = "zip"
  source_file = "${path.module}/../../labs/6-serverless/03-lambda-eventbridge/src/lambda_function.py"
  output_path = "${path.module}/.build/lambda_function.zip"
}

resource "aws_lambda_function" "finops" {
  # checkov:skip=CKV_AWS_117:Lambda invokes public AWS EC2 control-plane APIs and accesses no private VPC resources.
  # checkov:skip=CKV_AWS_272:Code signing config requires an external AWS Signer profile provisioned at org level.
  function_name                  = var.function_name
  role                           = aws_iam_role.lambda.arn
  handler                        = "lambda_function.lambda_handler"
  runtime                        = "python3.13"
  filename                       = data.archive_file.lambda_zip.output_path
  source_code_hash               = data.archive_file.lambda_zip.output_base64sha256
  timeout                        = 60
  memory_size                    = 128
  reserved_concurrent_executions = 2
  kms_key_arn                    = aws_kms_key.finops.arn

  dead_letter_config {
    target_arn = aws_sqs_queue.dlq.arn
  }

  tracing_config {
    mode = "Active"
  }

  environment {
    variables = {
      TARGET_REGIONS = var.target_regions
      TAG_KEY        = var.tag_key
      TAG_VALUE      = var.tag_value
      ACTION         = "stop"
      DRY_RUN        = var.dry_run ? "true" : "false"
    }
  }

  depends_on = [
    aws_cloudwatch_log_group.lambda,
    aws_iam_role_policy.lambda,
  ]
}

# ─── EventBridge Cron Schedule ───────────────────────────────────────────────
resource "aws_cloudwatch_event_rule" "schedule" {
  name                = "${var.function_name}-schedule"
  description         = "Trigger tag-scoped EC2 auto-shutdown on weeknights"
  schedule_expression = var.schedule_expression
}

resource "aws_cloudwatch_event_target" "lambda" {
  rule = aws_cloudwatch_event_rule.schedule.name
  arn  = aws_lambda_function.finops.arn
}

resource "aws_lambda_permission" "eventbridge" {
  statement_id  = "AllowExecutionFromEventBridge"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.finops.function_name
  principal     = "events.amazonaws.com"
  source_arn    = aws_cloudwatch_event_rule.schedule.arn
}
