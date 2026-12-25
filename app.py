"""
USA Pulse — News website with Adsterra ad management
Stack: Flask + SQLite (single file app)
Run:  python app.py   ->  http://127.0.0.1:5000
Admin: http://127.0.0.1:5000/admin  (default user: admin / pass: admin123)
"""
import os
import sqlite3
import secrets
from functools import wraps
from datetime import datetime
from flask import (Flask, render_template, request, redirect,
                   url_for, session, flash, g, abort)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "news.db")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", secrets.token_hex(32))

CATEGORIES = ["politics", "world", "business", "tech", "sports",
              "entertainment", "lifestyle"]

# Default ad slots. Each slot can hold any ad code (Adsterra, AdSense, etc.)
AD_SLOTS = [
    ("header_banner", "Header Banner (below navbar, all pages)"),
    ("sidebar_top", "Sidebar Top (home + article pages)"),
    ("sidebar_bottom", "Sidebar Bottom (home + article pages)"),
    ("in_article_1", "In-Article Ad 1 (after 2nd paragraph)"),
    ("in_article_2", "In-Article Ad 2 (after 5th paragraph)"),
    ("bottom_banner", "Bottom Banner (above footer, all pages)"),
]

# Example Adsterra-style placeholder — shown in slots until real code is pasted
AD_PLACEHOLDER = """
<div style="border:2px dashed #b91c1c;background:#fff5f5;padding:18px;
     text-align:center;color:#b91c1c;font-family:Arial,sans-serif;border-radius:6px;">
  <strong>AD SLOT</strong> — Paste your Adsterra ad code in
  <a href="/admin/ads">Admin &rarr; Ads</a> to show a live ad here.
</div>
"""


# ---------------------------------------------------------------- database
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DB_PATH)
    db.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        slug TEXT UNIQUE NOT NULL,
        category TEXT NOT NULL,
        image_url TEXT NOT NULL,
        excerpt TEXT NOT NULL,
        body TEXT NOT NULL,
        published_at TEXT NOT NULL,
        views INTEGER DEFAULT 0
    );
    CREATE TABLE IF NOT EXISTS ads (
        slot TEXT PRIMARY KEY,
        code TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS ad_impressions (
        slot TEXT PRIMARY KEY,
        count INTEGER DEFAULT 0
    );
    """)
    # default admin user
    cur = db.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        db.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                   ("admin", "admin123"))
    # default ad slots (placeholders)
    for slot, _ in AD_SLOTS:
        db.execute("INSERT OR IGNORE INTO ads (slot, code) VALUES (?, ?)",
                   (slot, AD_PLACEHOLDER))
        db.execute("INSERT OR IGNORE INTO ad_impressions (slot, count) "
                   "VALUES (?, 0)", (slot,))
    db.commit()
    db.close()


def get_ad(slot):
    """Return ad code for a slot and count an impression."""
    db = get_db()
    row = db.execute("SELECT code FROM ads WHERE slot=?", (slot,)).fetchone()
    code = row["code"] if row and row["code"] else AD_PLACEHOLDER
    try:
        db.execute("INSERT INTO ad_impressions (slot, count) VALUES (?,1) "
                   "ON CONFLICT(slot) DO UPDATE SET count = count + 1", (slot,))
        db.commit()
    except sqlite3.OperationalError:
        pass
    return code


@app.context_processor
def inject_globals():
    return {"CATEGORIES": CATEGORIES}


# ---------------------------------------------------------------- helpers
def slugify(text):
    slug = "".join(c if c.isalnum() else "-" for c in text.lower())
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")[:80]


def split_body_with_ads(body, ad1, ad2):
    """Insert in-article ads after 2nd and 5th paragraph."""
    paras = [p for p in body.split("\n") if p.strip()]
    out = []
    for i, p in enumerate(paras, 1):
        out.append(f"<p>{p}</p>")
        if i == 2 and ad1:
            out.append(ad1)
        if i == 5 and ad2:
            out.append(ad2)
    return "\n".join(out)


# ---------------------------------------------------------------- public
@app.route("/")
def home():
    db = get_db()
    featured = db.execute(
        "SELECT * FROM articles ORDER BY id DESC LIMIT 1").fetchone()
    latest = db.execute(
        "SELECT * FROM articles ORDER BY id DESC LIMIT 7 OFFSET 1").fetchall()
    sections = {}
    for cat in CATEGORIES:
        rows = db.execute(
            "SELECT * FROM articles WHERE category=? ORDER BY id DESC LIMIT 4",
            (cat,)).fetchall()
        if rows:
            sections[cat] = rows
    return render_template("index.html", featured=featured, latest=latest,
                           sections=sections,
                           ad_header=get_ad("header_banner"),
                           ad_side_top=get_ad("sidebar_top"),
                           ad_side_bot=get_ad("sidebar_bottom"),
                           ad_bottom=get_ad("bottom_banner"))


@app.route("/article/<slug>")
def article(slug):
    db = get_db()
    row = db.execute("SELECT * FROM articles WHERE slug=?", (slug,)).fetchone()
    if not row:
        abort(404)
    db.execute("UPDATE articles SET views = views + 1 WHERE id=?", (row["id"],))
    db.commit()
    related = db.execute(
        "SELECT * FROM articles WHERE category=? AND id != ? "
        "ORDER BY id DESC LIMIT 4", (row["category"], row["id"])).fetchall()
    return render_template("article.html", a=row, related=related,
                           body_html=split_body_with_ads(
                               row["body"], get_ad("in_article_1"),
                               get_ad("in_article_2")),
                           ad_header=get_ad("header_banner"),
                           ad_side_top=get_ad("sidebar_top"),
                           ad_side_bot=get_ad("sidebar_bottom"),
                           ad_bottom=get_ad("bottom_banner"))


@app.route("/category/<cat>")
def category(cat):
    if cat not in CATEGORIES:
        abort(404)
    db = get_db()
    rows = db.execute(
        "SELECT * FROM articles WHERE category=? ORDER BY id DESC",
        (cat,)).fetchall()
    return render_template("category.html", cat=cat, rows=rows,
                           ad_header=get_ad("header_banner"),
                           ad_side_top=get_ad("sidebar_top"),
                           ad_side_bot=get_ad("sidebar_bottom"),
                           ad_bottom=get_ad("bottom_banner"))


@app.route("/search")
def search():
    q = request.args.get("q", "").strip()
    rows = []
    if q:
        db = get_db()
        rows = db.execute(
            "SELECT * FROM articles WHERE title LIKE ? OR excerpt LIKE ? "
            "ORDER BY id DESC", (f"%{q}%", f"%{q}%")).fetchall()
    return render_template("search.html", q=q, rows=rows,
                           ad_header=get_ad("header_banner"),
                           ad_side_top=get_ad("sidebar_top"),
                           ad_side_bot=get_ad("sidebar_bottom"),
                           ad_bottom=get_ad("bottom_banner"))


# ---------------------------------------------------------------- admin
def login_required(f):
    @wraps(f)
    def wrapper(*a, **kw):
        if not session.get("user"):
            return redirect(url_for("admin_login"))
        return f(*a, **kw)
    return wrapper


@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        u = request.form.get("username", "").strip()
        p = request.form.get("password", "").strip()
        db = get_db()
        row = db.execute("SELECT * FROM users WHERE username=? AND password=?",
                         (u, p)).fetchone()
        if row:
            session["user"] = u
            return redirect(url_for("dashboard"))
        flash("Wrong username or password", "error")
    return render_template("admin/login.html")


@app.route("/admin/logout")
def admin_logout():
    session.pop("user", None)
    return redirect(url_for("admin_login"))


@app.route("/admin/dashboard")
@login_required
def dashboard():
    db = get_db()
    total = db.execute("SELECT COUNT(*) c FROM articles").fetchone()["c"]
    views = db.execute("SELECT COALESCE(SUM(views),0) v FROM articles").fetchone()["v"]
    top = db.execute("SELECT title, views FROM articles "
                     "ORDER BY views DESC LIMIT 5").fetchall()
    imps = db.execute("SELECT * FROM ad_impressions ORDER BY count DESC").fetchall()
    return render_template("admin/dashboard.html", total=total, views=views,
                           top=top, imps=imps)


@app.route("/admin/posts")
@login_required
def admin_posts():
    q = request.args.get("q", "").strip()
    db = get_db()
    if q:
        rows = db.execute("SELECT * FROM articles WHERE title LIKE ? "
                          "ORDER BY id DESC", (f"%{q}%",)).fetchall()
    else:
        rows = db.execute("SELECT * FROM articles ORDER BY id DESC").fetchall()
    return render_template("admin/posts.html", rows=rows, q=q)


@app.route("/admin/posts/new", methods=["GET", "POST"])
@login_required
def post_new():
    if request.method == "POST":
        save_article(None)
        flash("Article published!", "success")
        return redirect(url_for("admin_posts"))
    return render_template("admin/form.html", a=None, action=None)


@app.route("/admin/posts/edit/<int:aid>", methods=["GET", "POST"])
@login_required
def post_edit(aid):
    db = get_db()
    if request.method == "POST":
        save_article(aid)
        flash("Article updated!", "success")
        return redirect(url_for("admin_posts"))
    a = db.execute("SELECT * FROM articles WHERE id=?", (aid,)).fetchone()
    if not a:
        abort(404)
    return render_template("admin/form.html", a=a, action=aid)


def save_article(aid):
    db = get_db()
    title = request.form.get("title", "").strip()
    slug = slugify(title)
    vals = (title, slug, request.form.get("category"),
            request.form.get("image_url", "").strip(),
            request.form.get("excerpt", "").strip(),
            request.form.get("body", "").strip(),
            datetime.utcnow().strftime("%B %d, %Y"))
    if aid:
        db.execute("""UPDATE articles SET title=?, slug=?, category=?,
                      image_url=?, excerpt=?, body=? WHERE id=?""",
                   vals + (aid,))
    else:
        db.execute("""INSERT INTO articles
                      (title, slug, category, image_url, excerpt, body,
                       published_at) VALUES (?,?,?,?,?,?,?)""", vals)
    db.commit()


@app.route("/admin/posts/delete/<int:aid>", methods=["POST"])
@login_required
def post_delete(aid):
    db = get_db().execute("DELETE FROM articles WHERE id=?", (aid,))
    db.connection.commit()
    flash("Article deleted", "success")
    return redirect(url_for("admin_posts"))


@app.route("/admin/ads", methods=["GET", "POST"])
@login_required
def admin_ads():
    db = get_db()
    if request.method == "POST":
        slot = request.form.get("slot")
        code = request.form.get("code", "")
        db.execute("INSERT INTO ads (slot, code) VALUES (?,?) "
                   "ON CONFLICT(slot) DO UPDATE SET code=?",
                   (slot, code, code))
        db.commit()
        flash("Ad code saved for slot: " + slot, "success")
        return redirect(url_for("admin_ads"))
    codes = {r["slot"]: r["code"] for r in db.execute("SELECT * FROM ads")}
    imps = {r["slot"]: r["count"] for r in
            db.execute("SELECT * FROM ad_impressions")}
    return render_template("admin/ads.html", slots=AD_SLOTS,
                           codes=codes, imps=imps)


@app.route("/admin/password", methods=["GET", "POST"])
@login_required
def admin_password():
    db = get_db()
    if request.method == "POST":
        cur = request.form.get("current", "").strip()
        new = request.form.get("new", "").strip()
        row = db.execute("SELECT * FROM users WHERE username=?",
                         (session["user"],)).fetchone()
        if not new or len(new) < 6:
            flash("New password must be at least 6 characters", "error")
        elif row["password"] != cur:
            flash("Current password is wrong", "error")
        else:
            db.execute("UPDATE users SET password=? WHERE username=?",
                       (new, session["user"]))
            db.commit()
            flash("Password changed!", "success")
            return redirect(url_for("admin_login"))
    return render_template("admin/password.html")


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
