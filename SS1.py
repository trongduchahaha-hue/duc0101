# Import thư viện random để tạo số ngẫu nhiên
import random


ten = input("Nhập tên bệnh nhân: ")

gioi_tinh = input("Nhập giới tính: ")

nam_sinh = int(input("Nhập năm sinh: "))

so_dien_thoai = input("Nhập số điện thoại: ")

email = input("Nhập email: ")

trieu_chung = input("Nhập triệu chứng ban đầu: ")

chi_phi = float(input("Nhập chi phí khám: "))

so_ngau_nhien = random.randint(100, 999)

ma_benh_nhan = "BN" + str(nam_sinh) + str(so_ngau_nhien)


print("\n===== THẺ BỆNH NHÂN =====")

print("Mã bệnh nhân:", ma_benh_nhan)

print("Tên:", ten)

print("Giới tính:", gioi_tinh)

print("Năm sinh:", nam_sinh)

print("Số điện thoại:", so_dien_thoai)

print("Email:", email)

print("Triệu chứng:", trieu_chung)

print("Chi phí khám:", chi_phi)

print("\n===== KIỂU DỮ LIỆU =====")

print("Tên:", type(ten))

print("Giới tính:", type(gioi_tinh))

print("Năm sinh:", type(nam_sinh))

print("Số điện thoại:", type(so_dien_thoai))

print("Email:", type(email))

print("Triệu chứng:", type(trieu_chung))

print("Chi phí khám:", type(chi_phi))