# How to Add a Team Background Image to the Hero Section

## Quick Guide

The hero section (homepage with "View Fixtures" and "Our Team" buttons) is now full-screen and ready for a team background image!

## Option 1: Add Image via Django Admin (Easiest)

Currently, the hero section uses a gradient background. To add a team photo:

### Step 1: Prepare Your Image
- Use a high-quality team photo (rugby action shot or team group photo)
- Recommended size: 1920x1080 pixels or larger
- Format: JPG or PNG
- Keep file size under 2MB for fast loading

### Step 2: Upload to Static Folder
1. Place your image in: `static/images/hero-bg.jpg`
2. Name suggestions:
   - `hero-bg.jpg`
   - `team-photo.jpg`
   - `rugby-action.jpg`

### Step 3: Update the Home Template
Open `templates/rugby/home.html` and find line 8:

**BEFORE:**
```html
<section class="hero">
```

**AFTER:**
```html
<section class="hero" style="background-image: url('{% static 'images/hero-bg.jpg' %}');">
```

That's it! The image will now show as the background with a wine-colored overlay.

## Option 2: Multiple Hero Images (Advanced)

If you want different hero images for different pages or rotate images:

1. Add a field to a model or create a `SiteSettings` model
2. Upload via Django admin
3. Pass the image URL to the template context
4. Use: `style="background-image: url('{{ hero_image.url }}');"`

## Image Tips

### Best Image Types:
- ✅ Team in action on the field
- ✅ Team group photo
- ✅ Rugby match action shots
- ✅ Stadium or field background
- ❌ Avoid cluttered backgrounds
- ❌ Avoid images with lots of text

### Image Requirements:
- **Width**: At least 1920px (for desktop screens)
- **Height**: At least 1080px (full screen)
- **Aspect Ratio**: 16:9 works best
- **Format**: JPG (smaller file size) or PNG
- **File Size**: Keep under 500KB if possible (compress at https://tinypng.com)

## Current Styling

The hero section now features:
- **Full viewport height** (100vh) - fills entire screen
- **Wine/red overlay** (85% opacity) - maintains brand colors
- **Text shadows** - ensures text is readable over any image
- **Responsive** - adapts to all screen sizes
- **Backdrop blur** - slight blur on overlay for better text contrast

## Testing Your Image

After adding the image:
1. Refresh the homepage (Ctrl+F5 or Cmd+Shift+R)
2. Check on desktop (full screen)
3. Check on mobile (text should still be readable)
4. If text is hard to read, you can adjust overlay opacity in CSS

## Adjusting Overlay Darkness

If your image is too bright or dark, edit `static/css/style.css` line 171-176:

**Make overlay darker** (better for bright images):
```css
background: linear-gradient(
    135deg,
    rgba(107, 27, 63, 0.90) 0%,    /* Changed from 0.85 to 0.90 */
    rgba(139, 45, 84, 0.85) 50%,   /* Changed from 0.75 to 0.85 */
    rgba(193, 53, 77, 0.90) 100%   /* Changed from 0.85 to 0.90 */
);
```

**Make overlay lighter** (better for dark images):
```css
background: linear-gradient(
    135deg,
    rgba(107, 27, 63, 0.70) 0%,    /* Changed from 0.85 to 0.70 */
    rgba(139, 45, 84, 0.60) 50%,   /* Changed from 0.75 to 0.60 */
    rgba(193, 53, 77, 0.70) 100%   /* Changed from 0.85 to 0.70 */
);
```

## Example File Structure

```
gardasakhva/
├── static/
│   ├── images/
│   │   ├── hero-bg.jpg          ← Your team photo here
│   │   ├── logo.png
│   │   └── favicon.ico
│   └── css/
│       └── style.css
└── templates/
    └── rugby/
        └── home.html            ← Update this file
```

## Need Help?

If you need to adjust the hero section further:
1. Hero size: `static/css/style.css` line 147-160
2. Text sizes: `static/css/style.css` line 186-220
3. Overlay: `static/css/style.css` line 165-178

---

**Current Status:**
✅ Full-screen hero section
✅ Responsive design
✅ Wine/red overlay ready
⏳ Waiting for team background image

Once you add your team photo, the homepage will look stunning! 🏉
