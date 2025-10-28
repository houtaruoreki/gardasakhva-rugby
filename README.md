# გარდასახვა Rugby Club Website

A professional Django-based website for the Georgian rugby team **გარდასახვა** (Gardasakhva). Features a traditional wine/red color scheme and includes match management, team roster, news, photo gallery, sponsors section, and contact forms for youth enrollment and sponsorship inquiries.

## Features

- **Match Management**: Display upcoming fixtures and past results with scores
- **Team Roster**: Player profiles with photos, positions, jersey numbers, and statistics
- **News & Announcements**: Blog-style news section for team updates
- **Photo Gallery**: Organized photo collection from matches and events
- **Sponsors Section**: Tiered sponsor display with logos and links
- **Contact Form**: Youth team enrollment and sponsorship inquiry form
- **Django Admin Panel**: Easy content management for non-technical users
- **Responsive Design**: Mobile-friendly traditional wine/red theme
- **Youth Team Support**: Separate sections for senior and youth teams

## Technology Stack

- **Backend**: Django 4.2
- **Database**: SQLite (easily upgradeable to PostgreSQL)
- **Frontend**: HTML, CSS, JavaScript (no framework dependencies)
- **Styling**: Custom CSS with wine/red traditional theme
- **Deployment**: Ready for Render, Railway, or PythonAnywhere

## Project Structure

```
gardasakhva/
├── config/                 # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── rugby/                  # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin configuration
│   └── forms.py           # Contact form
├── templates/             # HTML templates
│   ├── base.html
│   └── rugby/
├── static/                # Static files (CSS, JS)
│   ├── css/
│   └── js/
├── media/                 # User uploads (created automatically)
├── requirements.txt       # Python dependencies
├── manage.py             # Django management script
└── README.md
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for version control)

### Local Development Setup

1. **Clone or Download the Project**
   ```bash
   cd path/to/gardasakhva
   ```

2. **Create a Virtual Environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**
   ```bash
   # Copy the example environment file
   cp .env.example .env

   # Generate a SECRET_KEY
   python generate_secret_key.py

   # Edit .env and add the generated SECRET_KEY
   ```

5. **Run Database Migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create Admin User**
   ```bash
   python manage.py createsuperuser
   # Follow prompts to create username and password
   ```

7. **Collect Static Files**
   ```bash
   python manage.py collectstatic
   ```

8. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

9. **Access the Website**
   - Website: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## Admin Panel Usage

The Django admin panel allows easy content management without coding knowledge.

### Adding Content

1. **Log in to Admin Panel** at `/admin/`

2. **Add a Match**:
   - Click "Matches" → "Add Match"
   - Fill in opponent, date, time, location
   - Select team (Senior/Youth)
   - Set status (Upcoming/Completed)
   - Add scores for completed matches
   - Save

3. **Add a Player**:
   - Click "Players" → "Add Player"
   - Enter name, jersey number, position
   - Upload photo (optional)
   - Add bio and statistics
   - Save

4. **Add News Article**:
   - Click "News" → "Add News"
   - Write title (slug will auto-generate)
   - Add content and excerpt
   - Upload featured image (optional)
   - Set published date
   - Check "Is published"
   - Save

5. **Add Gallery Photo**:
   - Click "Gallery images" → "Add Gallery image"
   - Upload image
   - Add title and description
   - Select category
   - Save

6. **Add Sponsor**:
   - Click "Sponsors" → "Add Sponsor"
   - Upload logo
   - Add name and website URL
   - Select tier (Platinum/Gold/Silver/Bronze)
   - Set display order
   - Check "Is active"
   - Save

7. **View Contact Messages**:
   - Click "Contact messages"
   - View inquiries from youth enrollment and sponsors
   - Mark as read when handled

## Deployment

### Option 1: Render (Recommended - Free Tier Available)

1. **Create Render Account** at https://render.com

2. **Create New Web Service**
   - Connect your GitHub repository
   - Or upload code via Git

3. **Configure Service**:
   - **Name**: gardasakhva-rugby
   - **Environment**: Python
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn config.wsgi:application`

4. **Environment Variables**:
   ```
   SECRET_KEY=your-generated-secret-key
   DEBUG=False
   ALLOWED_HOSTS=your-app-name.onrender.com
   ```

5. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment (first build takes ~5 minutes)

6. **Create Admin User** (via Render Shell):
   ```bash
   python manage.py createsuperuser
   ```

### Option 2: Railway (Free Tier Available)

1. **Create Railway Account** at https://railway.app

2. **New Project** → "Deploy from GitHub repo"

3. **Add Environment Variables**:
   ```
   SECRET_KEY=your-generated-secret-key
   DEBUG=False
   ALLOWED_HOSTS=${{RAILWAY_STATIC_URL}}
   ```

4. **Railway will auto-detect Django** and deploy

5. **Run Migrations** via Railway CLI:
   ```bash
   railway run python manage.py migrate
   railway run python manage.py createsuperuser
   ```

### Option 3: PythonAnywhere (Simple for Beginners)

1. **Create Account** at https://www.pythonanywhere.com (free tier available)

2. **Upload Code**:
   - Use Git or upload files via web interface

3. **Create Virtual Environment**:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 gardasakhva
   pip install -r requirements.txt
   ```

4. **Configure Web App**:
   - Go to "Web" tab → "Add a new web app"
   - Choose "Manual configuration"
   - Select Python 3.10
   - Set source code directory
   - Configure WSGI file to point to `config.wsgi`

5. **Configure Static Files**:
   - URL: `/static/`
   - Directory: `/path/to/project/staticfiles/`
   - URL: `/media/`
   - Directory: `/path/to/project/media/`

6. **Set Environment Variables** in WSGI file or via .env

7. **Run Migrations**:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic
   ```

## Customization

### Adding Team Logo

1. Add your logo file to `static/images/logo.png`
2. Update `templates/base.html` to replace the placeholder logo text

### Changing Colors

Edit `static/css/style.css` root variables:
```css
:root {
    --wine-dark: #6B1B3F;
    --wine-primary: #8B2D54;
    --red-primary: #C1354D;
    /* Modify as needed */
}
```

### Email Configuration

For production contact form emails, configure in `.env`:
```
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## Maintenance

### Weekly Updates (via Admin Panel)

The team manager can easily update:
- Add upcoming matches
- Update match results with scores
- Post team news and announcements
- Upload new photos to gallery
- Update player statistics

### Database Backup

**Important**: Regularly backup your database!

```bash
# SQLite backup
cp db.sqlite3 backup-$(date +%Y%m%d).sqlite3

# For production PostgreSQL
# Use hosting provider's backup features
```

## Troubleshooting

### Static Files Not Loading

```bash
python manage.py collectstatic --clear --no-input
```

### Database Issues

```bash
# Reset database (WARNING: Deletes all data)
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Port Already in Use

```bash
# Use different port
python manage.py runserver 8080
```

## Support & Documentation

- **Django Documentation**: https://docs.djangoproject.com/
- **Python Documentation**: https://docs.python.org/
- **Deployment Guides**:
  - Render: https://render.com/docs/deploy-django
  - Railway: https://docs.railway.app/guides/django
  - PythonAnywhere: https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/

## License

This project is created for **გარდასახვა Rugby Club**. All rights reserved.

## Credits

- **Design Inspiration**: Racing 92 (racing92.fr)
- **Framework**: Django
- **Fonts**: Google Fonts (Playfair Display, Roboto)

---

## Quick Start Checklist

- [ ] Install Python and dependencies
- [ ] Run migrations
- [ ] Create superuser
- [ ] Access admin panel
- [ ] Add initial content (matches, players, news)
- [ ] Upload team logo
- [ ] Test contact form
- [ ] Deploy to hosting platform
- [ ] Configure domain (optional)
- [ ] Train content manager on admin panel usage

For questions or issues, contact the development team.
