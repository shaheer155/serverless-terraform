output "api_invoke_url" {
  value       = "https://${aws_api_gateway_rest_api.api.id}.execute-api.${var.aws_region != "" ? var.aws_region : "us-east-1"}.amazonaws.com/dev/items"
  description = "Invoke URL for API Gateway"
}

output "lambda_name" {
  value = aws_lambda_function.api_handler.function_name
}

output "dynamodb_table" {
  value = aws_dynamodb_table.items.name
}
