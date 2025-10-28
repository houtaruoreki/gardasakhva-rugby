# Quick Deployment Guide for გარდასახვა Rugby Website

This guide provides step-by-step instructions for deploying the website to free hosting platforms.

## Before You Deploy

1. **Test Locally First**
   ```bash
   python manage.py runserver
   ```
   Make sure everything works on http://127.0.0.1:8000/

2. **Generate SECRET_KEY**
   ```bash
   python generate_secret_key.py
   ```
   Copy the output - you'll need it for deployment.

3. **Ensure Git Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

---

## Deployment Option 1: Render (RECOMMENDED)

**Best for**: Simple deployment with automatic HTTPS

### Step 1: Create Account
1. Go to https://render.com
2. Sign up with GitHub account (recommended) or email

### Step 2: Push Code to GitHub
1. Create repository on GitHub
2. Push your code:
   ```bash
   git remote add origin https://github.com/yourusername/gardasakhva.git
   git branch -M main
   git push -u origin main
   ```

### Step 3: Create Web Service on Render
1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Click "Connect" next to your gardasakhva repo

### Step 4: Configure Service
Fill in these settings:
- **Name**: `gardasakhva` (or your choice)
- **Environment**: `Python`
- **Branch**: `main`
- **Build Command**: `./build.sh`
- **Start Command**: `gunicorn config.wsgi:application`
- **Plan**: `Free`

### Step 5: Environment Variables
Click "Advanced" → Add Environment Variables:

```
SECRET_KEY=paste-your-generated-key-here
DEBUG=False
ALLOWED_HOSTS=gardasakhva.onrender.com
```
(Replace `gardasakhva` with your chosen service name)

### Step 6: Deploy
1. Click "Create Web Service"
2. Wait 5-10 minutes for first deployment
3. Watch the logs for any errors

### Step 7: Create Admin User
1. In Render dashboard, go to your service
2. Click "Shell" tab
3. Run:
   ```bash
   python manage.py createsuperuser
   ```
4. Follow prompts to create username and password

### Step 8: Access Your Site
- Your site: `https://gardasakhva.onrender.com`
- Admin panel: `https://gardasakhva.onrender.com/admin`

### Step 9: Upload Content
1. Log in to admin panel
2. Start adding matches, players, news, etc.

---

## Deployment Option 2: Railway

**Best for**: Quick deployments with good free tier

### Step 1: Create Account
1. Go to https://railway.app
2. Sign in with GitHub

### Step 2: New Project
1. Click "New Project"
2. Choose "Deploy from GitHub repo"
3. Select your gardasakhva repository

### Step 3: Environment Variables
1. Click on your deployed service
2. Go to "Variables" tab
3. Add:
   ```
   SECRET_KEY=your-generated-key
   DEBUG=False
   ```

### Step 4: Get Your Domain
1. Go to "Settings" tab
2. Click "Generate Domain"
3. Copy the URL (e.g., `gardasakhva-production.up.railway.app`)

### Step 5: Update ALLOWED_HOSTS
1. Add new variable:
   ```
   ALLOWED_HOSTS=gardasakhva-production.up.railway.app
   ```
2. Railway will automatically redeploy

### Step 6: Create Admin User
1. Install Railway CLI: https://docs.railway.app/develop/cli
2. In your project folder:
   ```bash
   railway login
   railway link
   railway run python manage.py migrate
   railway run python manage.py createsuperuser
   ```

### Step 7: Access Site
- Visit your Railway-provided URL
- Go to `/admin` to manage content

---

## Deployment Option 3: PythonAnywhere

**Best for**: Beginners, very straightforward

### Step 1: Create Account
1. Go to https://www.pythonanywhere.com
2. Create free "Beginner" account

### Step 2: Upload Code
Choose one method:

**Method A: Git**
1. Open "Consoles" → "Bash"
2. Clone repository:
   ```bash
   git clone https://github.com/yourusername/gardasakhva.git
   cd gardasakhva
   ```

**Method B: Upload**
1. Zip your project folder
2. Go to "Files" tab
3. Upload and extract

### Step 3: Create Virtual Environment
In Bash console:
```bash
mkvirtualenv --python=/usr/bin/python3.10 gardasakhva-env
cd gardasakhva
pip install -r requirements.txt
```

### Step 4: Create .env File
```bash
nano .env
```
Add:
```
SECRET_KEY=your-generated-key
DEBUG=False
ALLOWED_HOSTS=yourusername.pythonanywhere.com
```
Save with `Ctrl+O`, `Enter`, `Ctrl+X`

### Step 5: Setup Database
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic
```

### Step 6: Configure Web App
1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Choose "Python 3.10"

### Step 7: Configure WSGI
1. Click on WSGI configuration file link
2. Delete all content
3. Paste:
   ```python
   import os
   import sys

   path = '/home/yourusername/gardasakhva'
   if path not in sys.path:
       sys.path.append(path)

   os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
4. Replace `yourusername` with your PythonAnywhere username
5. Save

### Step 8: Configure Static Files
In "Web" tab, add two mappings:

**Static files:**
- URL: `/static/`
- Directory: `/home/yourusername/gardasakhva/staticfiles/`

**Media files:**
- URL: `/media/`
- Directory: `/home/yourusername/gardasakhva/media/`

### Step 9: Configure Virtualenv
In "Web" tab:
- Virtualenv: `/home/yourusername/.virtualenvs/gardasakhva-env`

### Step 10: Reload & Test
1. Click big green "Reload" button
2. Visit `https://yourusername.pythonanywhere.com`

---

## Post-Deployment Checklist

After deploying to any platform:

- [ ] Website loads correctly
- [ ] Can access admin panel at `/admin`
- [ ] Created superuser account
- [ ] Uploaded at least one test item of each type:
  - [ ] Match
  - [ ] Player
  - [ ] News article
  - [ ] Gallery image
  - [ ] Sponsor
- [ ] Tested contact form
- [ ] Checked all pages work
- [ ] Verified images upload correctly
- [ ] Mobile responsiveness check

---

## Common Issues & Solutions

### Issue: Static files not loading
**Solution**:
```bash
python manage.py collectstatic --no-input
```
Then reload/redeploy

### Issue: Database errors
**Solution**: Make sure migrations ran:
```bash
python manage.py migrate
```

### Issue: 403 Forbidden or CSRF errors
**Solution**: Check `ALLOWED_HOSTS` in environment variables matches your domain exactly

### Issue: Can't upload images
**Solution**: Make sure media directory exists and has write permissions

### Issue: Site shows "Application Error"
**Solution**: Check deployment logs for specific error messages

---

## Managing Content After Deployment

### Weekly Tasks
1. Log in to admin panel
2. Add upcoming matches
3. Update completed match scores
4. Post team news
5. Upload new photos

### When Adding New Players
1. Take/prepare player photo (800x1000px recommended)
2. Go to admin → Players → Add player
3. Fill all fields including stats
4. Upload photo
5. Save

### When Updating Sponsors
1. Get sponsor logo (PNG with transparent background preferred)
2. Admin → Sponsors → Add/Edit
3. Upload logo
4. Add website URL
5. Select appropriate tier
6. Save

---

## Getting Help

### Platform-Specific Help
- **Render**: https://render.com/docs/deploy-django
- **Railway**: https://docs.railway.app
- **PythonAnywhere**: https://help.pythonanywhere.com

### Django Issues
- Check Django documentation: https://docs.djangoproject.com
- Check error logs in hosting platform dashboard

### Need Support?
Contact the developer who set up this project for assistance.

---

## Updating the Site (for developers)

When you make changes to the code:

1. **Test locally first**
2. **Commit changes**:
   ```bash
   git add .
   git commit -m "Description of changes"
   git push origin main
   ```

3. **Deployment updates automatically** on:
   - Render: Automatically on push
   - Railway: Automatically on push
   - PythonAnywhere: Need to pull changes and reload:
     ```bash
     cd gardasakhva
     git pull
     python manage.py migrate
     python manage.py collectstatic --no-input
     # Then reload in Web tab
     ```

---

Good luck with your deployment! 🏉
