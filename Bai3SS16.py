patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bênh nhân đang điều trị")
    else:
        print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        for index,patient in enumerate(patient_list):
            print(f"{index+1}. Mã: {patient[0]: <5} | Tên: {patient[1]: <15} | Giới tính: {patient[2]: <5} | Bệnh: {patient[3]: <10}")
def validate_gender(gender_input):
    gender_input = gender_input.strip().lower()
    if gender_input == "nam" or gender_input == "nu":
        return True
    else:
        return False
def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    id_patien = input("Nhập mã bênh nhân: ").strip().upper()
    for patien in patient_list:
        if id_patien == patien[0]:
            print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
            return 
    if id_patien == "":
        print("Mã bệnh nhân không được để trống!")
        return 
    name_patien = input("Nhập tên bệnh nhân: ").strip().title()
    if name_patien == "":
        print("Tên bệnh nhân không được để trống!")
        return 
    gender_patien = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(gender_patien):
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
        gender_patien = input("Nhập giới tính Nam/Nu: ")
    disease_diagnosis = input("Nhập chuẩn đoán bệnh: ").capitalize()
    new_patien = [id_patien,name_patien,gender_patien,disease_diagnosis]
    patient_list.append(new_patien)
    print("Tiếp nhận bệnh nhân thành công")
def find_patient_index(patient_list, patient_id):
    for index,patient in enumerate(patient_list):
        if patient_id == patient[0]:
            return index
    return -1
def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    id_input = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if id_input == "":
        print("Mã bệnh nhân không được để trống")
        return
    check = find_patient_index(patient_list, id_input)
    if check == -1:
        print(f"Không tìm thấy hồ sơ mang mã {id_input}")
    else: 
        print(f"""Tìm thấy bệnh nhân: {patient_list[check][1]}
Chuẩn đoán hiện tại: {patients[check][3]}""")
        new_disease_diagnosis = input("Nhập chuẩn đoán mới: ").strip().capitalize()
        if new_disease_diagnosis == "":
            print("Chuẩn đoán bệnh không được để trống")
            return
        patient_list[check][3] = new_disease_diagnosis
        print("Cập nhật chuẩn đoán bệnh thành công")
def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    name_sick = input("Nhập từ khóa tên bệnh: ").strip()
    if name_sick == "":
        print("Từ khóa không được để trống")
        return 
    count = 0
    new_list = []
    for patien in patient_list:
        if name_sick.lower() in patien[3].lower():
            count += 1 
            new_list.append(patien)
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp")
        print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến {name_sick}")
    else:
        print("Kết quả tìm kiếm:")
        for index,patient in enumerate(new_list):
            print(f"{index+1}. Mã: {patient[0]: <5} | Tên: {patient[1]: <15} | Giới tính: {patient[2]: <5} | Bệnh: {patient[3]: <10}")

def main():
    while True:
        choose = input("""=== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI ===
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
Nhập lựa chọn của bạn: """)
        if choose == "1":
            display_patients(patients)
            print()
        elif choose == "2":
            add_patient(patients)
            print()
        elif choose == "3":
            update_diagnosis(patients)
            print()
        elif choose == "4":
            search_by_disease(patients)
            print()
        elif choose == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống")
            break
        else: 
            print("Lựa chọn không hợp lệ")
main()