"""
Apps Mahasiswa - Web Based
Aplikasi Manajemen Data Mahasiswa berbasis Web
Memenuhi semua persyaratan: OOP, File I/O, search, sort, regex, exception, time complexity
Entry point untuk menjalankan Flask app
"""

from flask import Flask, render_template, request, redirect, url_for, flash, session
from student_manager import StudentManager
from login_manager import LoginManager
import os

app = Flask(__name__)
app.secret_key = "mahasiswa_mana_2026"

# Inisialisasi manajer
student_manager = StudentManager("data/mahasiswa.txt")
login_manager = LoginManager("data/users.txt")

# Ensure data directory exists
if not os.path.exists("data"):
    os.makedirs("data")

@app.route("/")
def home():
    return redirect(url_for("login"))

# Middleware untuk check login
@app.before_request
def require_login():
    if request.endpoint is None:
        return

    allowed_endpoints = ['login', 'register', 'static']
    if request.endpoint not in allowed_endpoints:
        if 'username' not in session:
            return redirect(url_for('login'))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        success, message = login_manager.login(username, password)
        
        if success:
            flash("Login berhasil!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash(message, "error")
    
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        success, message = login_manager.register(username, password)
        
        if success:
            flash(message, "success")
            return redirect(url_for("login"))
        else:
            flash(message, "error")
    
    return render_template("register.html")

@app.route("/logout")
def logout():
    login_manager.logout()
    flash("Anda telah logout.", "info")
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    students = student_manager.get_all_students()
    return render_template("dashboard.html", students=students, count=len(students))

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        try:
            nama = request.form.get("nama")
            nim = request.form.get("nim")
            program_studi = request.form.get("program_studi")
            usia = request.form.get("usia")
            ipk = request.form.get("ipk")
            
            success, message = student_manager.add_student(nama, nim, program_studi, usia, ipk)
            
            if success:
                flash(message, "success")
            else:
                flash(message, "error")
            
            return redirect(url_for("dashboard"))
        except Exception as e:
            flash(f"Error: {str(e)}", "error")
            return redirect(url_for("dashboard"))
    
    return render_template("add_student.html")

@app.route("/edit/<nim>", methods=["GET", "POST"])
def edit_student(nim):
    student = student_manager.get_student_by_nim(nim)
    
    if not student:
        flash("Mahasiswa tidak ditemukan", "error")
        return redirect(url_for("dashboard"))
    
    if request.method == "POST":
        try:
            nama = request.form.get("nama")
            program_studi = request.form.get("program_studi")
            usia = request.form.get("usia")
            ipk = request.form.get("ipk")
            
            success, message = student_manager.update_student(nim, nama, program_studi, usia, ipk)
            
            if success:
                flash(message, "success")
            else:
                flash(message, "error")
            
            return redirect(url_for("dashboard"))
        except Exception as e:
            flash(f"Error: {str(e)}", "error")
            return redirect(url_for("dashboard"))
    
    return render_template("edit_student.html", student=student)

@app.route("/delete/<nim>")
def delete_student(nim):
    try:
        success, message = student_manager.delete_student(nim)
        
        if success:
            flash(message, "success")
        else:
            flash(message, "error")
        
        return redirect(url_for("dashboard"))
    except Exception as e:
        flash(f"Error: {str(e)}", "error")
        return redirect(url_for("dashboard"))

@app.route("/search", methods=["GET", "POST"])
def search_student():
    results_dict = {
        "results": [],
        "count": 0,
        "search_time": 0,
        "search_method": "linear",
        "time_complexity": "-",
        "search_key": ""
    }

    if request.method == "POST":
        search_method = request.form.get("search_method", "linear")
        search_key = request.form.get("search_key", "").strip()

        if search_key:
            try:
                if search_method == "linear":
                    results, search_time = student_manager.linear_search(search_key)
                    time_complexity = "O(n)"
                elif search_method == "binary":
                    results, search_time = student_manager.binary_search(search_key)
                    time_complexity = "O(log n)"
                else:
                    results, search_time = [], 0
                    time_complexity = "-"

                results_dict = {
                    "results": results,
                    "count": len(results),
                    "search_time": search_time,
                    "search_method": search_method,
                    "time_complexity": time_complexity,
                    "search_key": search_key
                }
            except Exception as e:
                flash(f"Error pencarian: {str(e)}", "error")

    return render_template("search.html", results=results_dict)
    
@app.route("/sort", methods=["GET", "POST"])
def sort_student():
    sort_method = request.form.get("sort_method", "bubble") if request.method == "POST" else "bubble"
    sort_order = request.form.get("sort_order", "asc") if request.method == "POST" else "asc"
    
    sorted_dict = {}
    
    try:
        students = student_manager.get_all_students()
        
        if sort_method == "bubble":
            sorted_students, sort_time = student_manager.bubble_sort(students, sort_order, "nama")
            time_complexity = "O(n^2)"
        elif sort_method == "insertion":
            sorted_students, sort_time = student_manager.insertion_sort(students, sort_order, "nama")
            time_complexity = "O(n^2)"
        elif sort_method == "selection":
            sorted_students, sort_time = student_manager.selection_sort(students, sort_order, "nama")
            time_complexity = "O(n^2)"
        elif sort_method == "merge":
            sorted_students, sort_time = student_manager.merge_sort(students, sort_order, "nama")
            time_complexity = "O(n log n)"
        elif sort_method == "shell":
            sorted_students, sort_time = student_manager.shell_sort(students, sort_order, "nama")
            time_complexity = "O(n^2)"
        
        sorted_dict = {
            "students": sorted_students,
            "count": len(sorted_students),
            "sort_time": sort_time,
            "sort_method": sort_method,
            "sort_order": sort_order,
            "time_complexity": time_complexity
        }
    except Exception as e:
        flash(f"Error pengurutan: {str(e)}", "error")
    
    return render_template("sort.html", sorted=sorted_dict)

@app.route("/info")
def info_complexity():
    return render_template("info.html")

if __name__ == "__main__":
    print("=" * 60)
    print("APPS MAHASISWA")
    print("Aplikasi Manajemen Data Mahasiswa")
    print("=" * 60)
    print("Jalankan: http://localhost:5000")
    print("Username default: admin")
    print("Password default: admin123")
    print("=" * 60)
    app.run(debug=True, port=5000)