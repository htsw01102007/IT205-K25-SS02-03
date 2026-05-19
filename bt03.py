print("=== HỆ THỐNG KHỞI TẠO & PHÂN LUỒNG BỆNH ÁN SỐ ===")

ho_ten = input("Nhập họ và tên bệnh nhân: ").strip()

if not ho_ten:
    print("\n[!] LỖI TỪ CHỐI: Họ và tên không được để trống hoặc chỉ chứa khoảng trắng!")
else:
    tuoi_str = input("Nhập tuổi bệnh nhân (0-150): ").strip()
    
    if not tuoi_str.lstrip('-').isdigit():
        print("\n[!] LỖI TỪ CHỐI: Tuổi phải là một số nguyên hợp lệ!")
    else:
        tuoi = int(tuoi_str)
        
        if tuoi < 0 or tuoi > 150:
            print(f"\n[!] LỖI TỪ CHỐI: Tuổi ({tuoi}) nằm ngoài phạm vi con người (0 - 150)!")
        else:
            if tuoi < 6:
                phan_luong = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
            elif tuoi >= 80:
                phan_luong = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
            else:
                phan_luong = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

            print("\n" + "=" * 65)
            print("                  PHIẾU KHÁM BỆNH ĐIỆN TỬ")
            print("=" * 65)
            print(f" - Họ tên bệnh nhân : {ho_ten.title()}") 
            print(f" - Tuổi             : {tuoi}")
            print(f" - Kết quả phân luồng: {phan_luong}")
            print("=" * 65)