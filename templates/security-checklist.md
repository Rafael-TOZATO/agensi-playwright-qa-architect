# Security review checklist

Use this checklist as a risk-based review aid. It is not a certification or penetration test.

## Identity and access
- [ ] Anonymous requests cannot access protected resources.
- [ ] Authenticated users cannot access another tenant's or user's resources.
- [ ] Role and permission boundaries are tested for allow and deny cases.
- [ ] Session expiration, logout, and token refresh follow the documented policy.
- [ ] Secrets are injected through environment variables or a secret manager.

## Input and API boundaries
- [ ] Invalid, oversized, malformed, and unexpected input is rejected safely.
- [ ] OpenAPI security requirements are checked per operation, not inferred globally.
- [ ] Error responses do not disclose stack traces, internal paths, credentials, or personal data.
- [ ] Rate limits and abuse controls are tested only in an authorized non-production environment.
- [ ] CORS, CSRF, and content-type behavior match the application's threat model.

## Browser and transport
- [ ] HTTPS is enforced in production.
- [ ] Security headers are checked against the deployment policy.
- [ ] Cookie Secure, HttpOnly, and SameSite attributes match session requirements.
- [ ] Sensitive information is absent from rendered content, URLs, logs, and test artifacts.

## Evidence and execution
- [ ] Tests use synthetic accounts and data.
- [ ] No test performs real purchases, payments, deletion, or irreversible changes.
- [ ] Traces, screenshots, and reports are reviewed for secrets before sharing.
- [ ] Every item is recorded as PASS, FAIL, or NOT RUN with evidence and environment.
- [ ] Manual security review is performed for risks that automation cannot prove.

A completed checklist does not establish that an application is vulnerability-free.
