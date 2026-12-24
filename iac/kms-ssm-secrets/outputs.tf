output "kms_key_arn" {
  description = "ARN of the rotating KMS CMK."
  value       = aws_kms_key.secrets.arn
}

output "ssm_parameter_arn" {
  description = "ARN of the encrypted SSM SecureString parameter."
  value       = aws_ssm_parameter.app_secret.arn
}

output "reader_iam_policy_arn" {
  description = "ARN of the least-privilege IAM policy for reading the secret."
  value       = aws_iam_policy.read_secret.arn
}
