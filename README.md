    # Full Auth Stack - Django + React

This repository provides a comprehensive starter skeleton showcasing many authentication methods between a Django backend and React frontend.

Included auth types:
- Django session authentication (login/logout)
- Token auth (dj-rest-auth / token)
- JWT (notes and placeholders for simplejwt)
- Social OAuth via django-allauth (Google, Facebook) - configure provider credentials
- Email verification and password reset (django-allauth + dj-rest-auth)
- Passwordless / Magic Link implementation (simple email token example)
- 2FA (TOTP) - placeholders for integration (django-otp, django-two-factor-auth recommended)
- SMS/Phone verification (placeholder - integrate Twilio Verify)
- SAML / Enterprise SSO (notes and placeholders)

## Quickstart
1. unzip and enter project
2. Edit backend/.env.example to set email and PUBLIC_BASE_URL
3. Start services:
   docker-compose up --build
4. Create migrations and create admin:
   docker exec -it <backend_container> python manage.py migrate
   docker exec -it <backend_container> python manage.py create_admin

## Notes
- This is a starter skeleton: many integrations require provider credentials and extra setup. See the README sections below for details.
- Recommended packages for production flows:
  - django-allauth (social login)
  - dj-rest-auth / djoser (REST endpoints)
  - djangorestframework-simplejwt (JWT)
  - django-otp / django-two-factor-auth (TOTP 2FA)
  - Twilio Verify for phone/SMS verification
  - SAML toolkit (python3-saml) for enterprise SSO

## What's included
- backend/ with accounts app (custom User model skeleton, magic link endpoint, user 'me' endpoint)
- frontend/ React demo UI with register/login/magic link buttons
- docker-compose, Dockerfiles, .env.example

If you want, I can:
- Implement full 2FA flow with django-two-factor-auth and frontend pages
- Add SimpleJWT endpoints and frontend token handling with refresh
- Wire up Google OAuth using test credentials and demonstrate full social login flow
- Add SMS-based passwordless via Twilio Verify

Tell me which of the above you'd like fully implemented next and I'll add it to the repo.
