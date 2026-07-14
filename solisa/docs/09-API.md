# API Specification

Base URL:
/api/v1

## Auth
POST /auth/request-otp
POST /auth/verify-otp
POST /auth/refresh
POST /auth/logout

## Profile
GET /me
PATCH /me

## Categories
GET /categories

## Questions
POST /questions
GET /questions
GET /questions/popular
GET /questions/{id}
GET /me/questions

## Supports
POST /questions/{id}/support
DELETE /questions/{id}/support

## Responses
GET /responses

## Notifications
GET /notifications
PATCH /notifications/{id}/read

Toutes les réponses utilisent JSON.
Authentification : Bearer JWT.
