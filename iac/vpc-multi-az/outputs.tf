output "vpc_id" {
  description = "ID of the created VPC."
  value       = aws_vpc.this.id
}

output "public_subnet_ids" {
  description = "IDs of the Multi-AZ public subnets."
  value       = [for s in aws_subnet.public : s.id]
}

output "private_subnet_ids" {
  description = "IDs of the Multi-AZ private subnets."
  value       = [for s in aws_subnet.private : s.id]
}

output "nat_gateway_public_ip" {
  description = "Elastic IP attached to the NAT Gateway."
  value       = aws_eip.nat.public_ip
}

output "flow_logs_log_group" {
  description = "CloudWatch Log Group storing encrypted VPC Flow Logs."
  value       = aws_cloudwatch_log_group.flow_logs.name
}
