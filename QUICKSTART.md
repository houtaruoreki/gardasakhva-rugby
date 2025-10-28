# Quick Start Guide - გარდასახვა Rugby Website

**For Complete Beginners** - Get the website running in 10 minutes!

## What You Need

- A computer (Windows, Mac, or Linux)
- Internet connection
- 10 minutes

## Step-by-Step Setup

### Step 1: Install Python

**Windows:**
1. Go to https://www.python.org/downloads/
2. Download Python 3.11 or newer
3. Run installer
4. ✅ Check "Add Python to PATH"
5. Click "Install Now"

**Mac:**
```bash
# Open Terminal and run:
brew install python3
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

### Step 2: Open Terminal/Command Prompt

**Windows:**
- Press `Windows + R`
- Type `cmd`
- Press Enter

**Mac/Linux:**
- Press `Cmd + Space`
- Type "Terminal"
- Press Enter

### Step 3: Navigate to Project Folder

```bash
cd path\to\gardasakhva
```

Example:
- Windows: `cd C:\Users\YourName\Documents\gardasakhva`
- Mac/Linux: `cd ~/Documents/gardasakhva`

### Step 4: Create Virtual Environment

Copy and paste this command:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` appear in your terminal.

### Step 5: Install Requirements

```bash
pip install -r requirements.txt
```

Wait 1-2 minutes for installation.

### Step 6: Setup Database

```bash
python manage.py migrate
```

### Step 7: Create Your Admin Account

```bash
python manage.py createsuperuser
```

Enter:
- Username: (your choice, e.g., "admin")
- Email: (optional, just press Enter)
- Password: (create a strong password)
- Password (again): (repeat password)

### Step 8: Start the Website

```bash
python manage.py runserver
```

### Step 9: Open in Browser

Open your web browser and go to:
- **Website**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

### Step 10: Add Content

1. Log in to admin panel with your username/password
2. Start adding:
   - Matches
   - Players
   - News articles
   - Photos
   - Sponsors

## Common Problems & Solutions

### "Python not found"
**Solution**: Make sure you checked "Add Python to PATH" during installation. Restart your computer and try again.

### "pip not found"
**Solution**:
```bash
python -m pip install --upgrade pip
```

### "Port already in use"
**Solution**: Use a different port:
```bash
python manage.py runserver 8080
```
Then visit http://127.0.0.1:8080/

### "Module not found"
**Solution**: Make sure virtual environment is activated (you should see `(venv)` in terminal), then:
```bash
pip install -r requirements.txt
```

### Website looks broken (no styling)
**Solution**:
```bash
python manage.py collectstatic
```

## Next Steps

1. ✅ Add your team logo to `static/images/logo.png`
2. ✅ Customize colors in `static/css/style.css`
3. ✅ Add initial content via admin panel
4. ✅ Test all pages
5. ✅ When ready, follow DEPLOYMENT_GUIDE.md to put online

## Video Tutorial Equivalent

If you prefer video instructions, this setup is similar to:
1. Installing Python
2. Creating a virtual environment
3. Running Django migrations
4. Starting Django development server
5. Accessing Django admin

Search YouTube for "Django setup tutorial" if you need visual guidance.

## Getting Help

### Error Messages
- Copy the error message
- Search Google: "Django [your error message]"
- Usually someone has solved it before

### Still Stuck?
- Read README.md for detailed information
- Check Django documentation: https://docs.djangoproject.com
- Contact your developer

## Daily Development Workflow

When you come back to work on the site:

1. **Open terminal in project folder**
2. **Activate virtual environment**:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
3. **Start server**: `python manage.py runserver`
4. **Make changes** via admin panel or code
5. **Stop server** when done: Press `Ctrl + C`

## Ready to Deploy?

Once your site looks good locally, see **DEPLOYMENT_GUIDE.md** for instructions on putting it online for free!

---

Remember: Don't be intimidated! Every developer started as a beginner. You've got this! 🏉
