import re
from datetime import datetime


class Mahasiswa:
    def __init__(self, nama, nim, program_studi, usia, ipk, waktu_input=None):
        self.__nama = nama
        self.__nim = nim
        self.__program_studi = program_studi
        self.__usia = usia
        self.__ipk = ipk
        self.__waktu_input = waktu_input or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def validasi_nim(self):
        return re.fullmatch(r'\d+', str(self.__nim).strip()) is not None

    def validasi_nama(self):
        return re.fullmatch(r'[A-Za-z\s]{3,}', self.__nama.strip()) is not None

    def validasi_usia(self):
        return re.fullmatch(r'^([1-9][0-9]?|100)$', str(self.__usia).strip()) is not None

    def validasi_ipk(self):
        return re.fullmatch(r'^([0-3]\.[0-9]{2}|4\.00)$', str(self.__ipk).strip()) is not None

    def get_nama(self):
        return self.__nama

    def get_nim(self):
        return self.__nim

    def get_program_studi(self):
        return self.__program_studi

    def get_usia(self):
        return self.__usia

    def get_ipk(self):
        return self.__ipk

    def get_waktu_input(self):
        return self.__waktu_input

    def set_nama(self, nama):
        self.__nama = nama

    def set_nim(self, nim):
        self.__nim = nim

    def set_program_studi(self, program_studi):
        self.__program_studi = program_studi

    def set_usia(self, usia):
        self.__usia = usia

    def set_ipk(self, ipk):
        self.__ipk = ipk

    def display(self):
        return f"""
Nama: {self.__nama}
NIM: {self.__nim}
Program Studi: {self.__program_studi}
Usia: {self.__usia}
IPK: {self.__ipk}
Waktu Input: {self.__waktu_input}
"""

    def __str__(self):
        return f"{self.__nama}|{self.__nim}|{self.__program_studi}|{self.__usia}|{self.__ipk}|{self.__waktu_input}"

    @classmethod
    def dari_string(cls, data_string):
        try:
            parts = data_string.strip().split("|")
            if len(parts) != 6:
                raise ValueError("Format data tidak valid")
            return cls(parts[0], parts[1], parts[2], int(parts[3]), float(parts[4]), parts[5])
        except Exception as e:
            raise Exception(f"Error parsing data: {str(e)}")

    def __lt__(self, other):
        return self.__nama.lower() < other.__nama.lower()

    def __eq__(self, other):
        return self.__nama.lower() == other.__nama.lower()