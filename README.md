# Parking Backend

## Deploy on Render

1. Import this repository as a Render Blueprint using `render.yaml`, or use the
   build, start, and health check settings in that file on an existing service.
2. Set `DATABASE_URL` to your PostgreSQL connection string. For an existing
   installation, use the current database connection string to retain its data.
   Render generates `SECRET_KEY` for a new Blueprint service.
3. Set `CSRF_TRUSTED_ORIGINS` to the Vercel HTTPS origin, without a path or
   trailing slash. If the Vercel domain is assigned afterward, enter the
   expected origin and update it once Vercel confirms the domain.
   Separate additional trusted origins with commas.
4. Verify that `https://<service>.onrender.com/healthz/` returns `ok`.
   Use the Render service origin as `RENDER_API_ORIGIN` on Vercel.

For local HTTP development, set `DEBUG=true`, `SECRET_KEY`, and your database
configuration in `config/.env`. Run `python manage.py migrate` and
`python manage.py runserver`.
