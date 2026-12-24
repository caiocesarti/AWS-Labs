output "lambda_function_arn" {
  description = "ARN of the FinOps EC2 auto-shutdown Lambda function."
  value       = aws_lambda_function.finops.arn
}

output "eventbridge_rule_arn" {
  description = "ARN of the EventBridge scheduled rule."
  value       = aws_cloudwatch_event_rule.schedule.arn
}

output "dlq_arn" {
  description = "ARN of the KMS-encrypted SQS Dead-Letter Queue."
  value       = aws_sqs_queue.dlq.arn
}
