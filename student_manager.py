import re
import time
import os
from datetime import datetime
from student import Mahasiswa


class StudentManager:
    def __init__(self, file_path):
        self.__file_path = file_path
        self.__students = []
        self.__load_from_file()

    def __load_from_file(self):
        try:
            folder = os.path.dirname(self.__file_path)
            if folder:
                os.makedirs(folder, exist_ok=True)

            if not os.path.exists(self.__file_path):
                with open(self.__file_path, 'w', encoding='utf-8') as f:
                    pass
                return

            with open(self.__file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line:
                        try:
                            self.__students.append(Mahasiswa.dari_string(line))
                        except Exception:
                            continue
        except Exception as e:
            raise Exception(f"Error loading data: {str(e)}")

    def __save_to_file(self):
        try:
            with open(self.__file_path, 'w', encoding='utf-8') as f:
                for student in self.__students:
                    f.write(str(student) + '\n')
        except Exception as e:
            raise Exception(f"Error saving data: {str(e)}")

    def validasi_nama(self, nama):
        return re.fullmatch(r'[A-Za-z\s]{3,}', nama.strip()) is not None

    def validasi_nim(self, nim):
        return re.fullmatch(r'\d+', str(nim).strip()) is not None

    def validasi_program_studi(self, program_studi):
        return re.fullmatch(r'[A-Za-z\s]{3,}', program_studi.strip()) is not None

    def validasi_ipk(self, ipk):
        try:
            ipk = float(ipk)
            return 0.00 <= ipk <= 4.00
        except (ValueError, TypeError):
            return False

    def validasi_usia(self, usia):
        try:
            usia = int(usia)
            return 1 <= usia <= 100
        except (ValueError, TypeError):
            return False

    def add_student(self, nama, nim, program_studi, usia, ipk):
        try:
            nama = nama.strip()
            nim = str(nim).strip()
            program_studi = program_studi.strip()

            if not self.validasi_nama(nama):
                return False, "Nama tidak valid (minimal 3 huruf)"
            if not self.validasi_nim(nim):
                return False, "NIM tidak valid (harus angka)"
            if not self.validasi_program_studi(program_studi):
                return False, "Program studi tidak valid (minimal 3 huruf)"
            if not self.validasi_usia(usia):
                return False, "Usia tidak valid (1-100)"
            if not self.validasi_ipk(ipk):
                return False, "IPK tidak valid (0.00-4.00)"

            if self.get_student_by_nim(nim):
                return False, "NIM sudah digunakan"

            self.__students.append(Mahasiswa(nama, nim, program_studi, int(usia), float(ipk)))
            self.__save_to_file()
            return True, "Mahasiswa berhasil ditambahkan!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def get_all_students(self):
        return list(self.__students)

    def get_student_by_nim(self, nim):
        nim = str(nim).strip()
        for student in self.__students:
            if str(student.get_nim()).strip() == nim:
                return student
        return None

    def update_student(self, nim, nama, program_studi, usia, ipk):
        try:
            nim = str(nim).strip()
            nama = nama.strip()
            program_studi = program_studi.strip()

            if not self.validasi_nama(nama):
                return False, "Nama tidak valid"
            if not self.validasi_program_studi(program_studi):
                return False, "Program studi tidak valid"
            if not self.validasi_usia(usia):
                return False, "Usia tidak valid"
            if not self.validasi_ipk(ipk):
                return False, "IPK tidak valid"

            student = self.get_student_by_nim(nim)
            if not student:
                return False, "Mahasiswa tidak ditemukan"

            student.set_nama(nama)
            student.set_program_studi(program_studi)
            student.set_usia(int(usia))
            student.set_ipk(float(ipk))
            self.__save_to_file()
            return True, "Data mahasiswa berhasil diupdate!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def delete_student(self, nim):
        try:
            nim = str(nim).strip()
            student = self.get_student_by_nim(nim)
            if not student:
                return False, "Mahasiswa tidak ditemukan"

            self.__students = [s for s in self.__students if str(s.get_nim()).strip() != nim]
            self.__save_to_file()
            return True, "Mahasiswa berhasil dihapus!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def _key_value(self, student, key):
        if key == 'nama':
            return student.get_nama().lower()
        if key == 'nim':
            return str(student.get_nim())
        if key == 'prodi':
            return student.get_program_studi().lower()
        if key == 'usia':
            return student.get_usia()
        if key == 'ipk':
            return student.get_ipk()
        return student.get_nama().lower()

    def linear_search(self, search_key):
        start_time = time.time()
        results = []
        search_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        search_key = search_key.lower().strip()

        for student in self.__students:
            if search_key in student.get_nama().lower():
                results.append({'student': student, 'waktu_pencarian': search_time})

        return results, time.time() - start_time

    def binary_search(self, search_key):
        start_time = time.time()
        search_key = search_key.lower().strip()
        search_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sorted_students, _ = self.merge_sort(self.__students, order='asc', key='nama')

        left = 0
        right = len(sorted_students) - 1
        results = []

        while left <= right:
            mid = (left + right) // 2
            mid_name = sorted_students[mid].get_nama().lower()

            if search_key == mid_name:
                results.append({'student': sorted_students[mid], 'waktu_pencarian': search_time})
                return results, time.time() - start_time
            elif search_key < mid_name:
                right = mid - 1
            else:
                left = mid + 1

        return results, time.time() - start_time

    def bubble_sort(self, arr, order='asc', key='nama'):
        start_time = time.time()
        res = list(arr)
        n = len(res)
        for i in range(n):
            for j in range(0, n - i - 1):
                val1 = self._key_value(res[j], key)
                val2 = self._key_value(res[j + 1], key)
                if (order == 'asc' and val1 > val2) or (order == 'desc' and val1 < val2):
                    res[j], res[j + 1] = res[j + 1], res[j]
        return res, time.time() - start_time

    def insertion_sort(self, arr, order='asc', key='nama'):
        start_time = time.time()
        res = list(arr)
        for i in range(1, len(res)):
            temp = res[i]
            j = i - 1
            while j >= 0:
                val1 = self._key_value(res[j], key)
                val2 = self._key_value(temp, key)
                if (order == 'asc' and val1 > val2) or (order == 'desc' and val1 < val2):
                    res[j + 1] = res[j]
                    j -= 1
                else:
                    break
            res[j + 1] = temp
        return res, time.time() - start_time

    def selection_sort(self, arr, order='asc', key='nama'):
        start_time = time.time()
        res = list(arr)
        n = len(res)
        for i in range(n):
            idx = i
            for j in range(i + 1, n):
                val1 = self._key_value(res[j], key)
                val2 = self._key_value(res[idx], key)
                if (order == 'asc' and val1 < val2) or (order == 'desc' and val1 > val2):
                    idx = j
            res[i], res[idx] = res[idx], res[i]
        return res, time.time() - start_time

    def merge_sort(self, arr, order='asc', key='nama'):
        start_time = time.time()
        res = self._merge_sort(list(arr), order, key)
        return res, time.time() - start_time

    def _merge_sort(self, data, order, key):
        if len(data) <= 1:
            return data
        mid = len(data) // 2
        left = self._merge_sort(data[:mid], order, key)
        right = self._merge_sort(data[mid:], order, key)
        return self._merge(left, right, order, key)

    def _merge(self, left, right, order, key):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            val_left = self._key_value(left[i], key)
            val_right = self._key_value(right[j], key)
            if (order == 'asc' and val_left <= val_right) or (order == 'desc' and val_left >= val_right):
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    def shell_sort(self, arr, order='asc', key='nama'):
        start_time = time.time()
        res = list(arr)
        n = len(res)
        gap = n // 2
        while gap > 0:
            for i in range(gap, n):
                temp = res[i]
                j = i
                while j >= gap:
                    val1 = self._key_value(res[j - gap], key)
                    val2 = self._key_value(temp, key)
                    if (order == 'asc' and val1 > val2) or (order == 'desc' and val1 < val2):
                        res[j] = res[j - gap]
                        j -= gap
                    else:
                        break
                res[j] = temp
            gap //= 2
        return res, time.time() - start_time