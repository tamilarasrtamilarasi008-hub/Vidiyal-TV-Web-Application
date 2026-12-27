from flask import Flask, render_template, request, redirect, url_for, session, flash
import psycopg
from psycopg.rows import dict_row
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)
app.secret_key = "vidiyal_tv_secret_key_2026"


# =========================================================
# DATABASE CONFIGURATION
# =========================================================

DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "vidiyal_tv"
DB_USER = "postgres"
DB_PASSWORD = "b24290"


def get_connection():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        row_factory=dict_row
    )


# =========================================================
# CREATE TABLES
# =========================================================

def create_tables():

    conn = None

    try:

        conn = get_connection()
        cur = conn.cursor()

        # USERS TABLE
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(150) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                phone VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # ADMIN TABLE
        cur.execute("""
            CREATE TABLE IF NOT EXISTS admin (
                id SERIAL PRIMARY KEY,
                username VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # NEWS TABLE
        cur.execute("""
            CREATE TABLE IF NOT EXISTS news (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                category VARCHAR(100),
                content TEXT NOT NULL,
                video_url TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # PROGRAMS TABLE
        cur.execute("""
            CREATE TABLE IF NOT EXISTS programs (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                category VARCHAR(100),
                description TEXT,
                program_date DATE,
                program_time TIME,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # VIDEOS TABLE
        cur.execute("""
            CREATE TABLE IF NOT EXISTS videos (
                id SERIAL PRIMARY KEY,
                video_name VARCHAR(255) NOT NULL,
                video_url TEXT NOT NULL,
                category VARCHAR(100),
                description TEXT,
                upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # FEEDBACK TABLE
        cur.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                email VARCHAR(150),
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # CATEGORIES TABLE
        cur.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Add missing columns if old tables exist
        cur.execute("""
            ALTER TABLE news
            ADD COLUMN IF NOT EXISTS category VARCHAR(100)
        """)

        cur.execute("""
            ALTER TABLE news
            ADD COLUMN IF NOT EXISTS video_url TEXT
        """)

        conn.commit()

        cur.close()
        conn.close()

        print("Database tables created successfully.")

    except Exception as e:

        print("Database Table Error:", e)

        if conn:
            conn.close()


# =========================================================
# INSERT DEFAULT ADMIN
# =========================================================

def insert_default_admin():

    conn = None

    try:

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT id
            FROM admin
            WHERE username = %s
        """, ("admin",))

        admin_user = cur.fetchone()

        if not admin_user:

            cur.execute("""
                INSERT INTO admin
                (username, password)
                VALUES (%s, %s)
            """, (
                "admin",
                generate_password_hash("admin123")
            ))

            conn.commit()

        cur.close()
        conn.close()

    except Exception as e:

        print("Admin Insert Error:", e)

        if conn:
            conn.close()


# =========================================================
# INSERT DEFAULT VIDEOS
# =========================================================

def insert_default_videos():

    conn = None

    videos = [

        (
            "Vidiyal TV Video 1",
            "https://youtu.be/KdsboDTiEZE",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 2",
            "https://youtu.be/rTZa3w_gB0o",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 3",
            "https://youtu.be/v_U25fRMErU",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 4",
            "https://youtu.be/xCV7Q-D8Kxw",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 5",
            "https://youtu.be/Ho5oCkNVX2M",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 6",
            "https://youtu.be/PpV4HnIly2o",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 7",
            "https://youtu.be/KISyRAXvaP4",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 8",
            "https://youtu.be/StyEeV1X-c4",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 9",
            "https://youtu.be/IJa7d1RlYmA",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 10",
            "https://youtu.be/FANjAypD9CM",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 11",
            "https://youtu.be/iVSCP2bYXSQ",
            "General",
            "Vidiyal TV video"
        ),

        (
            "Vidiyal TV Video 12",
            "https://youtu.be/nXDpXF8Q5Pk",
            "General",
            "Vidiyal TV video"
        )
    ]

    try:

        conn = get_connection()
        cur = conn.cursor()

        for video in videos:

            cur.execute("""
                SELECT id
                FROM videos
                WHERE video_url = %s
            """, (video[1],))

            existing = cur.fetchone()

            if not existing:

                cur.execute("""
                    INSERT INTO videos
                    (
                        video_name,
                        video_url,
                        category,
                        description
                    )
                    VALUES
                    (%s, %s, %s, %s)
                """, video)

        conn.commit()

        cur.close()
        conn.close()

        print("Default videos inserted successfully.")

    except Exception as e:

        print("Default Video Error:", e)

        if conn:
            conn.close()


# =========================================================
# HOME PAGE
# =========================================================

@app.route("/")
def index():

    return render_template("index.html")


# =========================================================
# ROLE PAGE
# =========================================================

@app.route("/role")
def role():

    return render_template("role.html")


# =========================================================
# USER REGISTER
# =========================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()
        phone = request.form.get("phone", "").strip()

        if not name or not email or not password:

            flash(
                "Please fill all required fields.",
                "error"
            )

            return redirect(
                url_for("register")
            )

        conn = None

        try:

            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                SELECT id
                FROM users
                WHERE email = %s
            """, (email,))

            existing_user = cur.fetchone()

            if existing_user:

                flash(
                    "Email already registered.",
                    "error"
                )

                cur.close()
                conn.close()

                return redirect(
                    url_for("register")
                )

            hashed_password = generate_password_hash(
                password
            )

            cur.execute("""
                INSERT INTO users
                (
                    name,
                    email,
                    password,
                    phone
                )
                VALUES
                (%s, %s, %s, %s)
            """, (
                name,
                email,
                hashed_password,
                phone
            ))

            conn.commit()

            cur.close()
            conn.close()

            flash(
                "Registration successful. Please login.",
                "success"
            )

            return redirect(
                url_for("login")
            )

        except Exception as e:

            print("Register Error:", e)

            if conn:
                conn.close()

            flash(
                "Registration failed.",
                "error"
            )

    return render_template("register.html")


# =========================================================
# USER LOGIN
# =========================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip()

        password = request.form.get(
            "password",
            ""
        ).strip()

        conn = None

        try:

            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                SELECT *
                FROM users
                WHERE email = %s
            """, (email,))

            user = cur.fetchone()

            cur.close()
            conn.close()

            if user and check_password_hash(
                user["password"],
                password
            ):

                session["user_id"] = user["id"]
                session["user_name"] = user["name"]

                return redirect(
                    url_for("user_dashboard")
                )

            flash(
                "Invalid email or password.",
                "error"
            )

        except Exception as e:

            print("Login Error:", e)

            if conn:
                conn.close()

            flash(
                "Login failed.",
                "error"
            )

    return render_template("login.html")


# =========================================================
# USER DASHBOARD
# =========================================================

@app.route("/user-dashboard")
def user_dashboard():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    return render_template(
        "user_dashboard.html"
    )


# =========================================================
# NEWS PAGE
# =========================================================

@app.route("/news")
def news():

    conn = None

    try:

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT *
            FROM news
            ORDER BY created_at DESC
        """)

        news_data = cur.fetchall()

        cur.close()
        conn.close()

        return render_template(
            "news.html",
            news=news_data
        )

    except Exception as e:

        print("News Error:", e)

        if conn:
            conn.close()

        return render_template(
            "news.html",
            news=[]
        )


# =========================================================
# PROGRAMS PAGE
# =========================================================

@app.route("/programs")
def programs():

    conn = None

    try:

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT *
            FROM programs
            ORDER BY program_date ASC,
                     program_time ASC
        """)

        programs_data = cur.fetchall()

        cur.close()
        conn.close()

        return render_template(
            "programs.html",
            programs=programs_data
        )

    except Exception as e:

        print("Programs Error:", e)

        if conn:
            conn.close()

        return render_template(
            "programs.html",
            programs=[]
        )


# =========================================================
# YOUTUBE EMBED FUNCTION
# =========================================================

def get_youtube_embed_url(url):

    if not url:
        return ""

    url = url.strip()

    if "youtu.be/" in url:

        video_id = url.split("youtu.be/")[1]

        video_id = video_id.split("?")[0]
        video_id = video_id.split("&")[0]

        return (
            "https://www.youtube.com/embed/"
            + video_id
        )

    if "youtube.com/watch?v=" in url:

        video_id = url.split("v=")[1]

        video_id = video_id.split("&")[0]

        return (
            "https://www.youtube.com/embed/" 
            + video_id 
        ) 
 
    if "youtube.com/embed/" in url: 
 
        return url 
 
    return url 
 
 
# ========================================================= 
# PUBLIC VIDEOS PAGE 
# ========================================================= 
 
@app.route("/videos") 
def videos(): 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        cur.execute(""" 
            SELECT * 
            FROM videos 
            ORDER BY upload_date DESC 
        """) 
 
        videos_data = cur.fetchall() 
 
        cur.close() 
        conn.close() 
 
        for video in videos_data: 
 
            video["embed_url"] = get_youtube_embed_url( 
                video["video_url"] 
            ) 
 
        return render_template( 
            "videos.html", 
            videos=videos_data 
        ) 
 
    except Exception as e: 
 
        print("Videos Error:", e) 
 
        if conn: 
            conn.close() 
 
        return render_template( 
            "videos.html", 
            videos=[] 
        ) 
 
 
# ========================================================= 
# FEEDBACK 
# ========================================================= 
 
@app.route("/feedback", methods=["GET", "POST"]) 
def feedback(): 
 
    if request.method == "POST": 
 
        name = request.form.get( 
            "name", 
            "" 
        ).strip() 
 
        email = request.form.get( 
            "email", 
            "" 
        ).strip() 
 
        message = request.form.get( 
            "message", 
            "" 
        ).strip() 
 
        if not message: 
 
            flash( 
                "Please enter your feedback.", 
                "error" 
            ) 
 
            return redirect( 
                url_for("feedback") 
            ) 
 
        conn = None 
 
        try: 
 
            conn = get_connection() 
            cur = conn.cursor() 
 
            cur.execute(""" 
                INSERT INTO feedback 
                ( 
                    name, 
                    email, 
                    message 
                ) 
                VALUES 
                (%s, %s, %s) 
            """, ( 
                name, 
                email, 
                message 
            )) 
 
            conn.commit() 
 
            cur.close() 
            conn.close() 
 
            flash( 
                "Feedback submitted successfully.", 
                "success" 
            ) 
 
            return redirect( 
                url_for("feedback") 
            ) 
 
        except Exception as e: 
 
            print("Feedback Error:", e) 
 
            if conn: 
                conn.close() 
 
            flash( 
                "Could not submit feedback.", 
                "error" 
            ) 
 
    return render_template( 
        "feedback.html" 
    ) 
 
 
# ========================================================= 
# CONTACT 
# ========================================================= 
 
@app.route("/contact", methods=["GET", "POST"]) 
def contact(): 
 
    if request.method == "POST": 
 
        name = request.form.get( 
            "name", 
            "" 
        ).strip() 
 
        email = request.form.get( 
            "email", 
            "" 
        ).strip() 
 
        message = request.form.get( 
            "message", 
            "" 
        ).strip() 
 
        conn = None 
 
        try: 
 
            conn = get_connection() 
            cur = conn.cursor() 
 
            cur.execute(""" 
                INSERT INTO feedback 
                ( 
                    name, 
                    email, 
                    message 
                ) 
                VALUES 
                (%s, %s, %s) 
            """, ( 
                name, 
                email, 
                message 
            )) 
 
            conn.commit() 
 
            cur.close() 
            conn.close() 
 
            flash( 
                "Your message has been sent.", 
                "success" 
            ) 
 
            return redirect( 
                url_for("contact") 
            ) 
 
        except Exception as e: 
 
            print("Contact Error:", e) 
 
            if conn: 
                conn.close() 
 
            flash( 
                "Could not send message.", 
                "error" 
            ) 
 
    return render_template( 
        "contact.html" 
    ) 
 
 
# ========================================================= 
# ADMIN LOGIN 
# ========================================================= 
 
@app.route("/admin-login", methods=["GET", "POST"]) 
def admin_login(): 
 
    if request.method == "POST": 
 
        username = request.form.get( 
            "username", 
            "" 
        ).strip() 
 
        password = request.form.get( 
            "password", 
            "" 
        ).strip() 
 
        if username == "admin" and password == "admin123": 
 
            session["admin_id"] = 1 
            session["admin_username"] = "admin" 
 
            return redirect( 
                url_for("admin_dashboard") 
            ) 
 
        flash( 
            "Invalid admin username or password.", 
            "error" 
        ) 
 
    return render_template( 
        "admin_login.html" 
    ) 
 
 
# ========================================================= 
# ADMIN DASHBOARD 
# ========================================================= 
 
@app.route("/admin/dashboard") 
def admin_dashboard(): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        cur.execute(""" 
            SELECT COUNT(*) AS count 
            FROM news 
        """) 
 
        news_count = cur.fetchone()["count"] 
 
        cur.execute(""" 
            SELECT COUNT(*) AS count 
            FROM programs 
        """) 
 
        program_count = cur.fetchone()["count"] 
 
        cur.execute(""" 
            SELECT COUNT(*) AS count 
            FROM videos 
        """) 
 
        video_count = cur.fetchone()["count"] 
 
        cur.execute(""" 
            SELECT COUNT(*) AS count 
            FROM users 
        """) 
 
        user_count = cur.fetchone()["count"] 
 
        cur.close() 
        conn.close() 
 
        return render_template( 
            "admin_dashboard.html", 
            news_count=news_count, 
            program_count=program_count, 
            video_count=video_count, 
            user_count=user_count 
        ) 
 
    except Exception as e: 
 
        print("Admin Dashboard Error:", e) 
 
        if conn: 
            conn.close() 
 
        return render_template( 
            "admin_dashboard.html", 
            news_count=0, 
            program_count=0, 
            video_count=0, 
            user_count=0 
        ) 
 
 
# ========================================================= 
# ADMIN NEWS 
# ========================================================= 
 
@app.route( 
    "/admin/news", 
    methods=["GET", "POST"] 
) 
def admin_news(): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        if request.method == "POST": 
 
            title = request.form.get( 
                "title", 
                "" 
            ).strip() 
 
            category = request.form.get( 
                "category", 
                "" 
            ).strip() 
 
            content = request.form.get( 
                "content", 
                "" 
            ).strip() 
 
            video_url = request.form.get( 
                "video_url", 
                "" 
            ).strip() 
 
            cur.execute(""" 
                INSERT INTO news 
                ( 
                    title, 
                    category, 
                    content, 
                    video_url 
                ) 
                VALUES 
                (%s, %s, %s, %s) 
            """, ( 
                title, 
                category, 
                content, 
                video_url 
            )) 
 
            conn.commit() 
 
            flash( 
                "News added successfully.", 
                "success" 
            ) 
 
        cur.execute(""" 
            SELECT * 
            FROM news 
            ORDER BY created_at DESC 
        """) 
 
        news_data = cur.fetchall() 
 
        cur.close() 
        conn.close() 
 
        return render_template( 
            "admin_news.html", 
            news=news_data 
        ) 
 
    except Exception as e: 
 
        print("Admin News Error:", e) 
 
        if conn: 
            conn.close() 
 
        flash( 
            "Could not manage news.", 
            "error" 
        ) 
 
        return redirect( 
            url_for("admin_dashboard") 
        ) 
 
 
# ========================================================= 
# EDIT NEWS 
# ========================================================= 
 
@app.route( 
    "/admin/news/edit/<int:news_id>", 
    methods=["GET", "POST"] 
) 
def edit_news(news_id): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        if request.method == "POST": 
 
            title = request.form.get( 
                "title", 
                "" 
            ).strip() 
 
            category = request.form.get( 
                "category", 
                "" 
            ).strip() 
 
            content = request.form.get( 
                "content", 
                "" 
            ).strip() 
 
            video_url = request.form.get( 
                "video_url", 
                "" 
            ).strip() 
 
            cur.execute(""" 
                UPDATE news 
                SET 
                    title = %s, 
                    category = %s, 
                    content = %s, 
                    video_url = %s 
                WHERE id = %s 
            """, ( 
                title, 
                category, 
                content, 
                video_url, 
                news_id 
            )) 
 
            conn.commit() 
 
            cur.close() 
            conn.close() 
 
            flash( 
                "News updated successfully.", 
                "success" 
            ) 
 
            return redirect( 
                url_for("admin_news") 
            ) 
 
        cur.execute(""" 
            SELECT * 
            FROM news 
            WHERE id = %s 
        """, (news_id,)) 
 
        news_item = cur.fetchone() 
 
        cur.close() 
        conn.close() 
 
        if not news_item: 
 
            flash( 
                "News not found.", 
                "error" 
            ) 
 
            return redirect( 
                url_for("admin_news") 
            ) 
 
        return render_template( 
            "edit_news.html", 
            news=news_item 
        ) 
 
    except Exception as e: 
 
        print("Edit News Error:", e) 
 
        if conn: 
            conn.close() 
 
        flash( 
            "Could not edit news.", 
            "error" 
        ) 
 
        return redirect( 
            url_for("admin_news") 
        ) 
 
 
# ========================================================= 
# DELETE NEWS 
# ========================================================= 
 
@app.route( 
    "/admin/news/delete/<int:news_id>" 
) 
def delete_news(news_id): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        cur.execute(""" 
            DELETE FROM news 
            WHERE id = %s 
        """, (news_id,)) 
 
        conn.commit() 
 
        cur.close() 
        conn.close() 
 
        flash( 
            "News deleted successfully.", 
            "success" 
        ) 
 
    except Exception as e: 
 
        print("Delete News Error:", e) 
 
        if conn: 
            conn.close() 
 
    return redirect( 
        url_for("admin_news") 
    ) 
 
 
# ========================================================= 
# ADMIN PROGRAMS 
# ========================================================= 
 
@app.route( 
    "/admin/programs", 
    methods=["GET", "POST"] 
) 
def admin_programs(): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        if request.method == "POST": 
 
            title = request.form.get( 
                "title", 
                "" 
            ).strip() 
 
            category = request.form.get( 
                "category", 
                "" 
            ).strip() 
 
            description = request.form.get( 
                "description", 
                "" 
            ).strip() 
 
            program_date = request.form.get( 
                "program_date", 
                "" 
            ).strip() 
 
            program_time = request.form.get( 
                "program_time", 
                "" 
            ).strip() 
 
            cur.execute(""" 
                INSERT INTO programs 
                ( 
                    title, 
                    category, 
                    description, 
                    program_date, 
                    program_time 
                ) 
                VALUES 
                (%s, %s, %s, %s, %s) 
            """, ( 
                title, 
                category, 
                description, 
                program_date, 
                program_time 
            )) 
 
            conn.commit() 
 
            flash( 
                "Program added successfully.", 
                "success" 
            ) 
 
        cur.execute(""" 
            SELECT * 
            FROM programs 
            ORDER BY program_date ASC, 
                     program_time ASC 
        """) 
 
        programs_data = cur.fetchall() 
 
        cur.close() 
        conn.close() 
 
        return render_template( 
            "admin_programs.html", 
            programs=programs_data 
        ) 
 
    except Exception as e: 
 
        print("Admin Programs Error:", e) 
 
        if conn: 
            conn.close() 
 
        flash( 
            "Could not manage programs.", 
            "error" 
        ) 
 
        return redirect( 
            url_for("admin_dashboard") 
        ) 
 
 
# ========================================================= 
# EDIT PROGRAM 
# ========================================================= 
 
@app.route( 
    "/admin/programs/edit/<int:program_id>", 
    methods=["GET", "POST"] 
) 
def edit_program(program_id): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        if request.method == "POST": 
 
            title = request.form.get( 
                "title", 
                "" 
            ).strip() 
 
            category = request.form.get( 
                "category", 
                "" 
            ).strip() 
 
            description = request.form.get( 
                "description", 
                "" 
            ).strip() 
 
            program_date = request.form.get( 
                "program_date", 
                "" 
            ).strip() 
 
            program_time = request.form.get( 
                "program_time", 
                "" 
            ).strip() 
 
            cur.execute(""" 
                UPDATE programs 
                SET 
                    title = %s, 
                    category = %s, 
                    description = %s, 
                    program_date = %s, 
                    program_time = %s 
                WHERE id = %s 
            """, ( 
                title, 
                category, 
                description, 
                program_date, 
                program_time, 
                program_id 
            )) 
 
            conn.commit() 
 
            cur.close() 
            conn.close() 
 
            flash( 
                "Program updated successfully.", 
                "success" 
            ) 
 
            return redirect( 
                url_for("admin_programs") 
            ) 
 
        cur.execute(""" 
            SELECT * 
            FROM programs 
            WHERE id = %s 
        """, (program_id,)) 
 
        program = cur.fetchone() 
 
        cur.close() 
        conn.close() 
 
        if not program: 
 
            flash( 
                "Program not found.", 
                "error" 
            ) 
 
            return redirect( 
                url_for("admin_programs") 
            ) 
 
        return render_template( 
            "edit_program.html", 
            program=program 
        ) 
 
    except Exception as e: 
 
        print("Edit Program Error:", e) 
 
        if conn: 
            conn.close() 
 
        flash( 
            "Could not edit program.", 
            "error" 
        ) 
 
        return redirect( 
            url_for("admin_programs") 
        ) 
 
 
# ========================================================= 
# DELETE PROGRAM 
# ========================================================= 
 
@app.route( 
    "/admin/programs/delete/<int:program_id>" 
) 
def delete_program(program_id): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        cur.execute(""" 
            DELETE FROM programs 
            WHERE id = %s 
        """, (program_id,)) 
 
        conn.commit() 
 
        cur.close() 
        conn.close() 
 
        flash( 
            "Program deleted successfully.", 
            "success" 
        ) 
 
    except Exception as e: 
 
        print("Delete Program Error:", e) 
 
        if conn: 
            conn.close() 
 
    return redirect( 
        url_for("admin_programs") 
    ) 
 
 
# ========================================================= 
# ADMIN VIDEOS 
# ========================================================= 
 
@app.route( 
    "/admin/videos", 
    methods=["GET", "POST"] 
) 
def admin_videos(): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        if request.method == "POST": 
 
            video_name = request.form.get( 
                "video_name", 
                "" 
            ).strip() 
 
            video_url = request.form.get( 
                "video_url", 
                "" 
            ).strip() 
 
            category = request.form.get( 
                "category", 
                "" 
            ).strip() 
 
            description = request.form.get( 
                "description", 
                "" 
            ).strip() 
 
            cur.execute(""" 
                INSERT INTO videos 
                ( 
                    video_name, 
                    video_url, 
                    category, 
                    description 
                ) 
                VALUES 
                (%s, %s, %s, %s) 
            """, ( 
                video_name, 
                video_url, 
                category, 
                description 
            )) 
 
            conn.commit() 
 
            flash( 
                "Video added successfully.", 
                "success" 
            ) 
 
        cur.execute(""" 
            SELECT * 
            FROM videos 
            ORDER BY upload_date DESC 
        """) 
 
        videos_data = cur.fetchall() 
 
        cur.close() 
        conn.close() 
 
        return render_template( 
            "admin_videos.html", 
            videos=videos_data 
        ) 
 
    except Exception as e: 
 
        print("Admin Videos Error:", e) 
 
        if conn: 
            conn.close() 
 
        flash( 
            "Could not manage videos.", 
            "error" 
        ) 
 
        return redirect( 
            url_for("admin_dashboard") 
        ) 
 
 
# ========================================================= 
# EDIT VIDEO 
# ========================================================= 
 
@app.route( 
    "/admin/videos/edit/<int:video_id>", 
    methods=["GET", "POST"] 
) 
def edit_video(video_id): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        if request.method == "POST": 
 
            video_name = request.form.get( 
                "video_name", 
                "" 
            ).strip() 
 
            video_url = request.form.get( 
                "video_url", 
                "" 
            ).strip() 
 
            category = request.form.get( 
                "category", 
                "" 
            ).strip() 
 
            description = request.form.get( 
                "description", 
                "" 
            ).strip() 
 
            cur.execute(""" 
                UPDATE videos 
                SET 
                    video_name = %s, 
                    video_url = %s, 
                    category = %s, 
                    description = %s 
                WHERE id = %s 
            """, ( 
                video_name, 
                video_url, 
                category, 
                description, 
                video_id 
            )) 
 
            conn.commit() 
 
            cur.close() 
            conn.close() 
 
            flash( 
                "Video updated successfully.", 
                "success" 
            ) 
 
            return redirect( 
                url_for("admin_videos") 
            ) 
 
        cur.execute(""" 
            SELECT * 
            FROM videos 
            WHERE id = %s 
        """, (video_id,)) 
 
        video = cur.fetchone() 
 
        cur.close() 
        conn.close() 
 
        if not video: 
 
            flash( 
                "Video not found.", 
                "error" 
            ) 
 
            return redirect( 
                url_for("admin_videos") 
            ) 
 
        return render_template( 
            "edit_video.html", 
            video=video 
        ) 
 
    except Exception as e: 
 
        print("Edit Video Error:", e) 
 
        if conn: 
            conn.close() 
 
        flash( 
            "Could not edit video.", 
            "error" 
        ) 
 
        return redirect( 
            url_for("admin_videos") 
        ) 
 
 
# ========================================================= 
# DELETE VIDEO 
# ========================================================= 
 
@app.route( 
    "/admin/videos/delete/<int:video_id>" 
) 
def delete_video(video_id): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        cur.execute(""" 
            DELETE FROM videos 
            WHERE id = %s 
        """, (video_id,)) 
 
        conn.commit() 
 
        cur.close() 
        conn.close() 
 
        flash( 
            "Video deleted successfully.", 
            "success" 
        ) 
 
    except Exception as e: 
 
        print("Delete Video Error:", e) 
 
        if conn: 
            conn.close() 
 
    return redirect( 
        url_for("admin_videos") 
    ) 
 
 
# ========================================================= 
# ADMIN FEEDBACK 
# ========================================================= 
 
@app.route("/admin/feedback") 
def admin_feedback(): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        cur.execute(""" 
            SELECT * 
            FROM feedback 
            ORDER BY created_at DESC 
        """) 
 
        feedback_data = cur.fetchall() 
 
        cur.close() 
        conn.close() 
 
        return render_template( 
            "admin_feedback.html", 
            feedback=feedback_data 
        ) 
 
    except Exception as e: 
 
        print("Admin Feedback Error:", e) 
 
        if conn: 
            conn.close() 
 
        return render_template( 
            "admin_feedback.html", 
            feedback=[] 
        ) 
 
 
# ========================================================= 
# ADMIN USERS 
# ========================================================= 
 
@app.route("/admin/users") 
def admin_users(): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        cur.execute(""" 
            SELECT id, 
                   name, 
                   email, 
                   phone, 
                   created_at 
            FROM users 
            ORDER BY created_at DESC 
        """) 
 
        users_data = cur.fetchall() 
 
        cur.close() 
        conn.close() 
 
        return render_template( 
            "admin_users.html", 
            users=users_data 
        ) 
 
    except Exception as e: 
 
        print("Admin Users Error:", e) 
 
        if conn: 
            conn.close() 
 
        return render_template( 
            "admin_users.html", 
            users=[] 
        ) 
 
 
# ========================================================= 
# ADMIN CATEGORIES 
# ========================================================= 
 
@app.route( 
    "/admin/categories", 
    methods=["GET", "POST"] 
) 
def admin_categories(): 
 
    if "admin_id" not in session: 
 
        return redirect( 
            url_for("admin_login") 
        ) 
 
    conn = None 
 
    try: 
 
        conn = get_connection() 
        cur = conn.cursor() 
 
        if request.method == "POST": 
 
            name = request.form.get( 
                "name", 
                "" 
            ).strip() 
 
            if name: 
 
                cur.execute(""" 
                    SELECT id 
                    FROM categories 
                    WHERE name = %s 
                """, (name,)) 
 
                existing = cur.fetchone() 
 
                if not existing: 
 
                    cur.execute(""" 
                        INSERT INTO categories 
                        (name) 
                        VALUES (%s) 
                    """, (name,)) 
 
                    conn.commit() 
 
                    flash( 
                        "Category added successfully.", 
                        "success" 
                    ) 
 
                else: 
 
                    flash( 
                        "Category already exists.", 
                        "error" 
                    ) 
 
        cur.execute(""" 
            SELECT * 
            FROM categories 
            ORDER BY name ASC 
        """) 
 
        categories_data = cur.fetchall() 
 
        cur.close() 
        conn.close() 
 
        return render_template( 
            "admin_categories.html", 
            categories=categories_data 
        ) 
 
    except Exception as e: 
 
        print("Admin Categories Error:", e) 
 
        if conn: 
            conn.close() 
 
        flash( 
            "Could not manage categories.", 
            "error" 
        ) 
 
        return redirect( 
            url_for("admin_dashboard") 
        ) 
 
 
# ========================================================= 
# LOGOUT 
# ========================================================= 
 
@app.route("/logout") 
def logout(): 
 
    session.clear() 
 
    return redirect( 
        url_for("index") 
    ) 
 
 
# ========================================================= 
# RUN APPLICATION 
# ========================================================= 
 
if __name__ == "__main__": 
 
    create_tables() 
 
    insert_default_admin() 
 
    insert_default_videos() 
 
    app.run( 
        debug=True, 
        host="127.0.0.1", 
        port=5000 
    )