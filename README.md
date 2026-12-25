# USA Pulse — Your USA News Website with Adsterra Ads

USA Pulse is a complete, ready-to-run news website with a built-in admin panel.
You can publish articles and paste your Adsterra ad codes — no coding needed.

## What's inside

```
usa-pulse/
├── app.py              # The whole website (Flask + SQLite)
├── seed.py             # Adds 20 demo articles (already run once; safe to re-run)
├── requirements.txt    # Needed Python packages
├── Procfile            # For free deployment (Render/Railway)
├── news.db             # SQLite database (already includes demo data + admin user)
├── static/style.css    # Site design
└── templates/          # Site + admin pages
    ├── base.html, index.html, article.html, category.html, search.html
    └── admin/ (login, dashboard, posts, form, ads, password)
```

## Features

- Homepage: hero article, latest news grid, category sections, trending sidebar
- Categories: Politics, World, Business, Tech, Sports, Entertainment, Lifestyle
- Article pages with related stories and in-content ads
- Search box in the navbar
- Mobile-friendly, clean newspaper design
- Admin panel at `/admin` (default login: **admin / admin123** — change it!)
  - Add / edit / delete articles (no code needed)
  - Paste Adsterra (or AdSense) ad codes into 6 ad slots — no code editing
  - Dashboard with page views per article and impressions per ad slot

## Run it on your own computer (local test)

1. Install Python 3.10+ from https://python.org
2. Open a terminal inside the `usa-pulse` folder and run:
   ```
   pip install -r requirements.txt
   python app.py
   ```
3. Open http://127.0.0.1:5000 in your browser.
4. Open http://127.0.0.1:5000/admin and log in with admin / admin123.

## Deploy FREE on Render (recommended, ~10 minutes)

1. Go to https://render.com and create a free account.
2. Put this project in a GitHub repository (create a free account at
   https://github.com, click "New repository", upload all the files).
3. On Render dashboard: click "New +" → "Web Service" → connect your GitHub repo.
4. Settings:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
   - Instance type: Free
5. Click "Create Web Service". In a few minutes you get a live URL like
   `https://your-site.onrender.com`.

(Railway works the same way: https://railway.app → New Project →
Deploy from GitHub repo. It auto-detects Python and the Procfile.)

Note: on Render's free plan the site sleeps when unused and the database
resets when re-deployed. Once you start earning, upgrade the plan or ask
a developer friend to help attach a disk — it costs a few dollars a month.

## Where to get Adsterra ad codes (step by step)

1. Sign up at https://adsterra.com (free). Publishers → register your site.
   Note: Adsterra may ask for some site traffic/age; while waiting for
   approval you can also use their "Direct Link" or SocialBar formats.
2. Once approved, log in → **Websites** → **Add Website** → enter your
   live site URL → wait for approval.
3. Go to **Ad Units** → **+ Add Ad Unit**. Choose a format:
   - **Banner 728x90 / 320x50** → good for the header and bottom slots
   - **300x250 / 300x600** → good for the sidebar slots
   - **Native Banner** → good for in-article slots
4. Copy the generated code snippet (it looks like
   `<script src="https://..."></script>` or an `<iframe ...>` block).
5. On your website, go to **/admin** → **Ad Codes**:
   - paste the 728x90 banner into `header_banner` and `bottom_banner`
   - paste 300x250 into `sidebar_top` and `sidebar_bottom`
   - paste Native Banner into `in_article_1` and `in_article_2`
6. Click Save. The placeholder box disappears and your live ad shows instantly.

## Earning tips

- Adsterra pays per impression/click (CPM/CPA). More visitors = more income.
- Share your articles on Facebook, X, Reddit etc. to get visitors.
- Post fresh news regularly from the admin panel — search engines love that.
- Never click your own ads (your account will be banned).
- Check **/admin → Dashboard** to see which articles and ad slots perform best.

## Security note

The admin password is stored in the SQLite database. Change it right after
your first login: **/admin → Change Password**.
