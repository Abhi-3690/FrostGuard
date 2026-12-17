
# FrostGuard System Architecture

## Overview

FrostGuard is an intelligent winter safety and
protection platform designed for outdoor and
night-shift workers.

## Frontend

- React
- Vite
- JavaScript
- Responsive CSS

## Backend

- Python
- AWS Lambda
- Amazon API Gateway

## Storage

- Amazon DynamoDB

## Weather Intelligence

- External weather API
- Weather data validation
- Occupation-aware risk engine

## Safety Monitoring

- Worker shift management
- Periodic check-ins
- Missed check-in detection
- Amazon EventBridge
- Amazon SNS

## Deployment

- AWS SAM
- Amazon CloudWatch
- Amazon S3 and CloudFront (planned)

## Main Workflow

1. Worker registers.
2. Weather data is retrieved.
3. Risk engine evaluates conditions.
4. Safety recommendations are generated.
5. Worker starts a shift.
6. Worker completes scheduled check-ins.
7. Overdue check-ins are evaluated.
8. Configured notifications are sent.
