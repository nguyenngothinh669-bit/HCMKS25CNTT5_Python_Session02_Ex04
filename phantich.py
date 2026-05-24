try:
    age = int(input("Nhập tuổi: "))
    systolic_bp = int(input("Nhập huyết áp tâm thu (mmHg): "))
    blood_sugar = int(input("Nhập đường huyết (mg/dL): ")) 

    if age < 0 or systolic_bp <0 or blood_sugar < 0:
        print("LỖI: Dữ liệu nhập vào không hợp lệ (số âm).") 
    else:
        if age < 75 and (90<= systolic_bp <= 140) and blood_sugar <150:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        else:
            print("KẾT QUẢ: TỪ CHỐI PHẪU THUẬT.")

            if age >= 75:
                print("- Lý do: Tuổi quá cao (>= 75).")
            if not (90 <= systolic_bp <= 140):
                print("- Lý do: Huyết áp không nằm trong giới hạn an toàn (90-140).")
            if blood_sugar >= 150:
                print("- Lý do: Đường huyết quá cao (>= 150).")

except ValueError:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (phải là số nguyên).")