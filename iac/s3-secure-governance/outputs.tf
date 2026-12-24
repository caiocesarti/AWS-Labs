output "data_bucket_arn" {
  description = "ARN of the primary governed S3 bucket."
  value       = aws_s3_bucket.data.arn
}

output "access_logs_bucket_arn" {
  description = "ARN of the dedicated Server Access Logs bucket."
  value       = aws_s3_bucket.access_logs.arn
}

output "kms_key_arn" {
  description = "ARN of the KMS CMK encrypting S3 objects."
  value       = aws_kms_key.s3.arn
}
