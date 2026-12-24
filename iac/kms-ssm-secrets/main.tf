terraform {
  required_version = ">= 1.9.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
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

# ─── KMS CMK with Explicit Key Policy (Admin vs. Usage Separation) ───────────
data "aws_iam_policy_document" "secrets_kms" {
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
    sid    = "AllowSSMServiceUsage"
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
      type        = "AWS"
      identifiers = ["arn:aws:iam::${data.aws_caller_identity.current.account_id}:root"]
    }

    condition {
      test     = "StringEquals"
      variable = "kms:ViaService"
      values   = ["ssm.${data.aws_region.current.region}.amazonaws.com"]
    }
  }
}

resource "aws_kms_key" "secrets" {
  description             = "KMS CMK for SSM Parameter Store SecureString secrets"
  deletion_window_in_days = 30
  enable_key_rotation     = true
  policy                  = data.aws_iam_policy_document.secrets_kms.json
}

resource "aws_kms_alias" "secrets" {
  name          = "alias/${var.project_name}-${var.environment}-secrets"
  target_key_id = aws_kms_key.secrets.key_id
}

# ─── SSM Parameter Store SecureString (Placeholder — Overwrite Out-of-Band) ──
resource "aws_ssm_parameter" "app_secret" {
  name        = "/${var.project_name}/${var.environment}/database/connection-string"
  description = "Encrypted application connection string placeholder (update out-of-band)"
  type        = "SecureString"
  key_id      = aws_kms_key.secrets.arn
  value       = "REPLACE_OUT_OF_BAND_VIA_CLI_OR_CI"

  lifecycle {
    ignore_changes = [value]
  }
}

# ─── Least-Privilege Reader IAM Policy ───────────────────────────────────────
data "aws_iam_policy_document" "read_secret" {
  statement {
    sid       = "ReadSpecificSSMParameter"
    effect    = "Allow"
    actions   = ["ssm:GetParameter"]
    resources = [aws_ssm_parameter.app_secret.arn]
  }

  statement {
    sid       = "DecryptViaSSMOnly"
    effect    = "Allow"
    actions   = ["kms:Decrypt"]
    resources = [aws_kms_key.secrets.arn]

    condition {
      test     = "StringEquals"
      variable = "kms:ViaService"
      values   = ["ssm.${data.aws_region.current.region}.amazonaws.com"]
    }
  }
}

resource "aws_iam_policy" "read_secret" {
  name        = "${var.project_name}-${var.environment}-read-app-secret"
  description = "Least-privilege read access to the encrypted SSM SecureString parameter"
  policy      = data.aws_iam_policy_document.read_secret.json
}
