
# ❄️ FrostGuard

### Intelligent Winter Safety & Protection Platform

**Tagline:** Don't Just Track the Weather. Protect the People Facing It.

FrostGuard is an AWS-powered winter safety platform designed to help outdoor and night-shift workers understand weather-related risks and take appropriate safety precautions.

## Problem

Outdoor workers can face challenging winter conditions, including:

- Low temperatures
- Dense fog and poor visibility
- Cold-weather exposure
- Unsafe commuting conditions
- Lack of personalized safety guidance

## Solution

FrostGuard combines weather intelligence, occupation-aware risk assessment, personalized safety recommendations and worker check-ins.

## Core Features

- Live weather monitoring
- Intelligent winter risk assessment
- Occupation-aware safety recommendations
- Worker profiles
- Shift management
- Periodic safety check-ins
- Missed check-in monitoring
- Trusted-contact notifications

## Technology Stack

### Frontend
- React
- Vite
- JavaScript
- CSS

### Backend
- Python
- AWS Lambda
- Amazon API Gateway

### AWS Infrastructure
- Amazon DynamoDB
- Amazon EventBridge
- Amazon SNS
- Amazon CloudWatch
- AWS SAM

### External Integration
- Weather API

## Architecture

See [System Architecture](docs/architecture.md).

## Repository Structure

```text
FrostGuard/
├── frontend/
├── backend/
├── infrastructure/
├── docs/
├── scripts/
└── .github/
```

## Local Development

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

### Backend dependencies

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### AWS deployment

Install and configure AWS CLI and AWS SAM CLI.

Review `infrastructure/template.yaml` before deploying.

## Team Development

Development branches:

- `feature/backend-aws`
- `feature/frontend-ui`
- `feature/weather-safety`

All completed features must be submitted through pull requests to `main`.

## Project Status

Phase 1: Repository foundation.

Implementation and deployment are in progress.

## Safety Disclaimer

FrostGuard is a safety-awareness prototype.
It does not replace emergency services, professional
medical advice or official weather warnings.

## License

MIT License.
