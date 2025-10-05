E-commerce Admin Dashboard (Production build)
============================================

This archive contains a production-ready skeleton for an e-commerce admin dashboard.
It includes:
  - backend/ : Flask API (production-ready container)
  - frontend/ : pre-built static frontend (served by nginx)
  - nginx/ : reverse proxy config + SSL placeholders
  - docker-compose.yml : runs mongo, backend, frontend, nginx
  - Instructions to run & notes below

IMPORTANT:
- The included SSL files in nginx/ssl are placeholders. Replace them with real certificates
  from Let's Encrypt or your CA for production.
- Default admin user created by seed: username=admin password=adminpass
- Update backend/.env to set a secure JWT_SECRET before deployment.

How to run (production, with Docker):
-------------------------------------
1. Ensure Docker & Docker Compose are installed and running.
2. Extract this archive and cd into the project directory.
3. (Optional) Edit backend/.env to set MONGO_URI and JWT_SECRET.
4. Replace nginx/ssl/fullchain.pem and privkey.pem with valid certificate files.
5. Run:
     docker-compose up --build -d
6. Wait for containers to start. Visit https://localhost (or your domain).

To seed demo data (after containers are up):
--------------------------------------------
1. Enter the backend container or run seed script against running mongo.
   Example:
     docker exec -it flask_api python seed.py

Troubleshooting & Notes:
-------------------------
- If nginx fails to start, check that the certificate files are valid and readable.
- For local testing without HTTPS, you can map nginx to only port 80 and remove ssl lines;
  or access backend on http://localhost:5000 directly.
- This project contains a minimal static frontend for demonstration. Replace with a real
  production React build if needed (put files into frontend/build).
