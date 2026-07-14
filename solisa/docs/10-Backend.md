# Backend Architecture

Framework : FastAPI

## Modules
auth/
users/
categories/
questions/
supports/
responses/
notifications/
admin/
audit/

## Structure

routers/
schemas/
models/
services/
repositories/
core/

## Sécurité
- JWT
- BCrypt
- Rate limiting
- Validation Pydantic

## Logs
Toutes les opérations sensibles sont historisées.

## Tests
pytest
httpx
