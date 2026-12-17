
# FrostGuard API Documentation

Base URL:
To be configured after AWS deployment.

## Health

GET /health

Purpose:
Check backend availability.

## Workers

POST /workers
GET /workers/{id}
PUT /workers/{id}

## Weather

GET /weather?city={city}

## Risk Assessment

POST /risk/analyze

## Check-ins

POST /checkins
GET /checkins/{worker_id}

## Shifts

POST /shifts/start
POST /shifts/end

## Alerts

GET /alerts/{worker_id}

## Trusted Contacts

POST /contacts

Note:
Request and response schemas will be finalized
by the backend owner before integration.
