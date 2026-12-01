# Parking Backend

## Deploy on Render

1. Import this repository as a Render Blueprint using `render.yaml`, or use the
   build, start, and health check settings in that file on an existing service.
2. Django creates a local SQLite database during startup migrations. Render
   generates `SECRET_KEY` for a new Blueprint service. For manual setup, add
   `SECRET_KEY` with **Generate** and set `DEBUG=false`.
3. Set `CSRF_TRUSTED_ORIGINS` to the Vercel HTTPS origin, without a path or
   trailing slash. If the Vercel domain is assigned afterward, enter the
   expected origin and update it once Vercel confirms the domain.
   Separate additional trusted origins with commas.
4. Verify that `https://<service>.onrender.com/healthz/` returns `ok`.
   Use the Render service origin as `RENDER_API_ORIGIN` on Vercel.

Render's free web service loses local SQLite data on redeploy, restart, or
spin-down. For persistent SQLite storage, attach a persistent disk to a paid
service and set `SQLITE_PATH` to a file on the disk, such as
`/var/data/db.sqlite3` when the disk is mounted at `/var/data`.
An existing deployment can continue using PostgreSQL with its configured
`DATABASE_URL`, `DB_URL`, or `DB_NAME` settings. Remove those settings to switch
to SQLite. Switching databases requires a separate transfer of existing data.

For local HTTP development, set `DEBUG=true` and `SECRET_KEY` in
`config/.env`. Run `python manage.py migrate` and `python manage.py runserver`.
Django stores local data in `db.sqlite3` by default.
