#!/bin/bash
set -e

echo "🔹 Installing Python dependencies..."
pip install -r lambda/requirements.txt -t lambda/

echo "🔹 Zipping Lambda function..."
cd lambda
zip -r ../lambda.zip .
cd ..

echo "✅ Lambda package created successfully: lambda.zip"
