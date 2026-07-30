# Security.md

## Authentication
- **Status:** Implemented for sensitive endpoints (`/api/Auth/Profile`).
- **Mechanism:** JWT-based authentication is utilized for user sessions.
- **Observation:** The `/api/Auth/Login` endpoint is currently exposed without rate limiting or account lockout mechanisms, making it susceptible to brute-force attacks.

## Authorization
- **Status:** Basic authorization is present for the profile endpoint.
- **Observation:** There is no explicit mention of Role-Based Access Control (RBAC) or Attribute-Based Access Control (ABAC) for administrative or resource-specific actions.

## Secret Management
- **Observation:** No explicit secret management strategy is documented. Ensure that JWT signing keys and database credentials are not hardcoded and are managed via secure environment variables or a dedicated Key Vault.

## Input Validation
- **Observation:** The `Login` request model accepts raw credentials. Ensure that input validation (length, character restrictions) is enforced to prevent injection attacks and that passwords are never logged.

## Error Handling
- **Observation:** Error responses are not defined. Ensure that the API does not leak stack traces or internal system information in error responses, which could aid an attacker in reconnaissance.

## Logging
- **Observation:** No logging strategy is defined. Security-critical events (failed logins, unauthorized access attempts, token generation) must be logged to a secure, centralized location for auditability.

## Security Risks
1. **Brute-Force Vulnerability:** The `Login` endpoint lacks protection against automated credential stuffing.
2. **Information Disclosure:** Lack of defined error handling may lead to verbose error messages.
3. **Transport Security:** Ensure all endpoints are strictly enforced over HTTPS to prevent man-in-the-middle (MITM) attacks.
4. **Token Security:** Ensure JWTs are issued with appropriate expiration times and that the implementation includes a mechanism for token revocation (e.g., refresh tokens or blacklisting).

## Recommendations
- **Implement Rate Limiting:** Apply rate limiting to the `/api/Auth/Login` endpoint to mitigate brute-force attempts.
- **Enforce HTTPS:** Ensure HSTS (HTTP Strict Transport Security) is enabled.
- **Secure Secret Storage:** Utilize Azure Key Vault, AWS Secrets Manager, or HashiCorp Vault for managing signing keys.
- **Audit Logging:** Implement structured logging for all authentication and authorization events.
- **Input Sanitization:** Validate all incoming request payloads against strict schemas to prevent injection.

**Tags:** security, review, authentication