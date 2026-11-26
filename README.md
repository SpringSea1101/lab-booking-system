# Lab Booking System

A work-in-progress web application for managing laboratory reservations. This snapshot implements the student account and administrator workflows that the booking module will use.

## Current functionality

- Users can register, sign in, edit their profile, update their password, and upload a profile image.
- Administrators can search a paginated list of users and create, edit, or delete accounts.
- The Vue 3 interface uses Element Plus forms and Axios. FastAPI validates JWTs and checks permissions before administrator operations. SQLAlchemy stores user records in MySQL.

The lab management page is a placeholder. Reservation submission, approval, and the AI booking assistant are planned.

## Run locally

1. Create an empty MySQL database and a user with access to it. In `backend/`, copy `.env.example` to `.env`, set the database URL, and set a random JWT signing secret.
2. From `backend/`, create and activate a Python virtual environment, run `python -m pip install -r requirements.txt`, then `python -m uvicorn app.main:app --reload`.
3. From `frontend/`, run `npm ci` and `npm run dev` using a Node.js version supported by `frontend/package.json`. Open the local URL printed by Vite. The development server proxies API requests to port 8000.

[Login request flow](others/登录请求完整流程图.svg) · [Course reference](https://ai.codenice.cn/free/ai-smart-lab-booking)
