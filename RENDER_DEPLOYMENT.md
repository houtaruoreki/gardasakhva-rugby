# Render Deployment Guide

Quick guide to deploy your Georgian Rugby website to Render.

## 🎉 Good News: No Shell Access Required!

This project now automatically creates an admin user during deployment, so you don't need paid shell access on Render! The default credentials are `admin`/`admin123` (customizable via environment variables).

## Fix CSRF Error

If you're getting "CSRF verification failed" error, follow these steps:

### In Render Dashboard:

1. Go to your web service dashboard
2. Click on **Environment** tab
3. Add the following environment variable:

**Key:** `CSRF_TRUSTED_ORIGINS`
**Value:** `https://your-app-name.onrender.com`

Replace `your-app-name` with your actual Render app URL.

### Example:

If your Render URL is: `https://gardasakhva-rugby.onrender.com`

Set:
```
CSRF_TRUSTED_ORIGINS=https://gardasakhva-rugby.onrender.com
```

### For Custom Domain:

If you have a custom domain like `gardasakhva.ge`:
```
CSRF_TRUSTED_ORIGINS=https://gardasakhva.ge,https://gardasakhva-rugby.onrender.com
```

## Complete Environment Variables for Render

Set these in your Render dashboard:

```
SECRET_KEY=your-generated-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-app-name.onrender.com
CSRF_TRUSTED_ORIGINS=https://your-app-name.onrender.com
```

## Generate Secret Key

Run this command locally to generate a secure secret key:

```bash
python generate_secret_key.py
```

Copy the output and use it as your SECRET_KEY in Render.

## Database

Render provides a free PostgreSQL database. To use it:

1. Create a PostgreSQL database in Render
2. Copy the "Internal Database URL"
3. Add it as `DATABASE_URL` environment variable in your web service

## Deploy Steps

1. **Connect GitHub Repository**
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New +" → "Web Service"
   - Connect your GitHub repo: `houtaruoreki/gardasakhva-rugby`

2. **Configure Service**
   - Name: `gardasakhva-rugby`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - Start Command: `gunicorn config.wsgi:application`

3. **Set Environment Variables**
   ```
   SECRET_KEY=<your-secret-key>
   DEBUG=False
   ALLOWED_HOSTS=gardasakhva-rugby.onrender.com
   CSRF_TRUSTED_ORIGINS=https://gardasakhva-rugby.onrender.com

   # Optional: Custom admin credentials (defaults: admin/admin123)
   DJANGO_SUPERUSER_USERNAME=admin
   DJANGO_SUPERUSER_EMAIL=admin@gardasakhva.ge
   DJANGO_SUPERUSER_PASSWORD=your-secure-password-here
   ```

4. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Admin user will be created automatically during deployment!

5. **Login to Admin** (No Shell Access Needed!)
   - Default credentials: `admin` / `admin123`
   - Or use your custom credentials if you set environment variables
   - Visit: `https://your-app-name.onrender.com/admin`
   - **Important:** Change the password after first login!

## After Deployment

Visit:
- Main site: `https://your-app-name.onrender.com`
- Admin panel: `https://your-app-name.onrender.com/admin`

## Troubleshooting

### CSRF Error Still Appearing?

1. Make sure CSRF_TRUSTED_ORIGINS includes `https://` prefix
2. Make sure URL matches exactly (no trailing slash)
3. Redeploy after adding environment variable
4. Check logs in Render dashboard for specific errors

### Static Files Not Loading?

Render uses WhiteNoise (already configured). Make sure:
- Build command includes `python manage.py collectstatic --noinput`
- Check Render logs for any errors during collectstatic

### Database Errors?

- Make sure you've added PostgreSQL database
- Check DATABASE_URL is set correctly
- Verify migrations ran successfully in build logs

## Free Tier Limitations

Render free tier:
- ✅ 750 hours/month (enough for one app)
- ✅ HTTPS included
- ⚠️ Sleeps after 15 minutes of inactivity
- ⚠️ Cold starts take 30-60 seconds
- 💡 Upgrade to paid tier ($7/mo) for always-on service

## Support

Check Render logs:
- Dashboard → Your Service → "Logs" tab
- Look for errors related to CSRF, database, or static files

For more help: https://render.com/docs
