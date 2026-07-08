# Implementation Plan: Forgot Password Feature

**Date:** [Current Date]  
**Feature:** Forgot Password / Password Reset

## 1. Objective
Add a secure "Forgot Password" flow allowing users to reset their password via email link.

## 2. User Flow
1. User clicks "Forgot Password?" on login page
2. Enters email address
3. System sends reset link (if account exists)
4. User clicks link → goes to reset password form
5. User sets new password
6. Redirected to login page with success message

## 3. Technical Requirements
- Single-use, time-limited reset token (1 hour)
- Reuse existing email sending system
- CSRF protection on forms
- Rate limiting (existing middleware)
- Graceful degradation if email not configured
- Strong password policy check (reuse existing function)

## 4. Database Changes
Add to `users` table:
- `reset_token TEXT`
- `reset_token_expires REAL`

## 5. Files to Create / Modify

### New Files:
- `backend/app/services/password_reset_service.py`
- `frontend/templates/forgot-password.html`
- `frontend/templates/reset-password.html`

### Modified Files:
- `backend/app/db/session.py` (add columns + migration)
- `backend/app/api/routes/auth.py` (add 4 new routes)
- `frontend/templates/login.html` (add forgot password link)

## 6. Implementation Steps

**Step 1: Database**
- Add columns in CREATE TABLE
- Add migration in init_db()

**Step 2: Service Layer**
- Create `password_reset_service.py` with:
  - `request_password_reset(email)`
  - `reset_password(token, new_password)`

**Step 3: Routes**
- Add GET/POST for `/forgot-password`
- Add GET/POST for `/reset-password`

**Step 4: Frontend**
- Create forgot password form
- Create reset password form
- Add link in login page

**Step 5: Testing**
- Test full flow
- Test invalid/expired token
- Test email not configured case

## 7. Security Considerations
- Token is high-entropy + time limited
- Token cleared after successful use
- No token reflection in HTML
- Rate limit on reset requests
- CSRF protection
- Password strength validation

## 8. Acceptance Criteria
- User can reset password successfully
- Old token becomes invalid after use
- Link expires after 1 hour
- Works with and without email configured
- Follows existing code style