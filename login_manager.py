import re
import os
from datetime import datetime
from flask import session

class LoginManager:
    def __init__(self, file_path):
        self.__file_path = file_path
        self.__logged_in_user = None
        self.__login_time = None
        folder = os.path.dirname(self.__file_path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        if not os.path.exists(self.__file_path):
            self.__create_file()

    def __create_file(self):
        with open(self.__file_path, 'w', encoding='utf-8') as f:
            f.write("admin|admin123|2024-01-01 00:00:00\n")

    def validasi_username(self, username):
        pattern = r'^[a-zA-Z0-9]{3,}$'
        return re.match(pattern, username)

    def validasi_password(self, password):
        pattern = r'^.{6,}$'
        return re.match(pattern, password)

    def register(self, username, password):
        try:
            if not self.validasi_username(username):
                return False, "Username harus minimal 3 karakter (huruf/angka)"
            if not self.validasi_password(password):
                return False, "Password minimal 6 karakter"
            if self.__user_exists(username):
                return False, "Username sudah digunakan"

            with open(self.__file_path, 'a', encoding='utf-8') as f:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"{username}|{password}|{timestamp}\n")

            return True, "Registrasi berhasil! Silakan login"
        except Exception as e:
            return False, f"Error registrasi: {str(e)}"

    def __user_exists(self, username):
        try:
            with open(self.__file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    parts = line.strip().split('|')
                    if parts and parts[0] == username:
                        return True
            return False
        except:
            return False

    def login(self, username, password):
        try:
            with open(self.__file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    parts = line.strip().split('|')
                    if len(parts) >= 2:
                        stored_username = parts[0]
                        stored_password = parts[1]
                        if stored_username == username:
                            if stored_password == password:
                                self.__logged_in_user = username
                                self.__login_time = datetime.now()
                                session['username'] = username
                                return True, "Login berhasil!"
                            else:
                                return False, "Password salah! Silakan masukkan password yang benar."
            return False, "Username tidak ditemukan!"
        except Exception as e:
            return False, f"Error login: {str(e)}"

    def logout(self):
        self.__logged_in_user = None
        self.__login_time = None
        session.pop('username', None)

    def is_logged_in(self):
        return self.__logged_in_user is not None

    def get_logged_in_user(self):
        return self.__logged_in_user

    def get_login_time(self):
        return self.__login_time