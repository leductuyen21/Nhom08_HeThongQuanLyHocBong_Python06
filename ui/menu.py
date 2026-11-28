
from models.sinh_vien import SinhVien
from models.hoc_bong import HocBong
from models.ho_so_hoc_bong import HoSoHocBong
from models.thong_ke import ThongKe


class Menu:
    def __init__(self, ql_sv, ql_hb, ql_xet):
        self.ql_sv = ql_sv
        self.ql_hb = ql_hb
        self.ql_xet = ql_xet

    def nhap_so(self, thong_bao):
        while True:
            try:
                return float(input(thong_bao))
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")

    # MENU CHÍNH
    def menu_chinh(self):
        while True:
            print("\n========== QUẢN LÝ HỌC BỔNG ==========")
            print("1. Quản lý sinh viên")
            print("2. Quản lý học bổng")
            print("3. Đăng ký học bổng")
            print("4. Xét duyệt học bổng")
            print("5. Thống kê học bổng")
            print("0. Thoát chương trình")

            chon = input("Nhập lựa chọn: ")

            if chon == "1":
                self.menu_sinh_vien()
            elif chon == "2":
                self.menu_hoc_bong()
            elif chon == "3":
                self.dang_ky_hoc_bong()
            elif chon == "4":
                self.xet_duyet_hoc_bong()
            elif chon == "5":
                self.thong_ke()
            elif chon == "0":
                print("Đã thoát chương trình!")
                break
            else:
                print("Lựa chọn không hợp lệ!")

    # QUẢN LÝ SINH VIÊN
    def menu_sinh_vien(self):
        while True:
            print("\n========== QUẢN LÝ SINH VIÊN ==========")
            print("1. Thêm sinh viên")
            print("2. Xóa sinh viên")
            print("3. Tìm sinh viên")
            print("4. Hiển thị danh sách")
            print("0. Quay lại")

            chon = input("Nhập lựa chọn: ")

            if chon == "1":
                ma_sv = input("Mã sinh viên: ")
                ho_ten = input("Họ tên: ")
                lop = input("Lớp: ")
                gpa = self.nhap_so("GPA: ")
                diem_rl = self.nhap_so("Điểm rèn luyện: ")

                if not (0 <= gpa <= 4 and 0 <= diem_rl <= 100):
                    print("Thông tin điểm không hợp lệ!")
                    continue

                sv = SinhVien(ma_sv, ho_ten, lop, gpa, diem_rl)
                self.ql_sv.them_sinh_vien(sv)

            elif chon == "2":
                ma_sv = input("Mã sinh viên cần xóa: ")
                self.ql_sv.xoa_sinh_vien(ma_sv)

            elif chon == "3":
                ma_sv = input("Mã sinh viên cần tìm: ")
                sv = self.ql_sv.tim_sinh_vien(ma_sv)

                if sv:
                    sv.gioi_thieu()
                else:
                    print("Không tìm thấy sinh viên!")

            elif chon == "4":
                self.ql_sv.hien_thi_danh_sach()

            elif chon == "0":
                break

            else:
                print("Lựa chọn không hợp lệ!")

    # QUẢN LÝ HỌC BỔNG
    def menu_hoc_bong(self):
        while True:
            print("\n========== QUẢN LÝ HỌC BỔNG ==========")
            print("1. Thêm học bổng")
            print("2. Xóa học bổng")
            print("3. Tìm học bổng")
            print("4. Hiển thị danh sách")
            print("0. Quay lại")

            chon = input("Nhập lựa chọn: ")

            if chon == "1":
                ma_hb = input("Mã học bổng: ")
                ten_hb = input("Tên học bổng: ")
                gia_tri = self.nhap_so("Giá trị học bổng: ")
                gpa = self.nhap_so("GPA tối thiểu: ")
                diem_rl = self.nhap_so("Điểm rèn luyện tối thiểu: ")

                if gia_tri < 0 or not (0 <= gpa <= 4) or not (0 <= diem_rl <= 100):
                    print("Thông tin học bổng không hợp lệ!")
                    continue

                hb = HocBong(ma_hb, ten_hb, gia_tri, gpa, diem_rl)
                self.ql_hb.them_hoc_bong(hb)

            elif chon == "2":
                ma_hb = input("Mã học bổng cần xóa: ")
                self.ql_hb.xoa_hoc_bong(ma_hb)

            elif chon == "3":
                ma_hb = input("Mã học bổng cần tìm: ")
                hb = self.ql_hb.tim_hoc_bong(ma_hb)

                if hb:
                    hb.hien_thi()
                else:
                    print("Không tìm thấy học bổng!")

            elif chon == "4":
                self.ql_hb.hien_thi_danh_sach()

            elif chon == "0":
                break

            else:
                print("Lựa chọn không hợp lệ!")

    # ĐĂNG KÝ HỌC BỔNG
    def dang_ky_hoc_bong(self):
        print("\n========== ĐĂNG KÝ HỌC BỔNG ==========")

        ma_sv = input("Mã sinh viên: ")
        sv = self.ql_sv.tim_sinh_vien(ma_sv)

        if sv is None:
            print("Không tìm thấy sinh viên!")
            return

        self.ql_hb.hien_thi_danh_sach()

        ma_hb = input("Mã học bổng muốn đăng ký: ")
        hb = self.ql_hb.tim_hoc_bong(ma_hb)

        if hb is None:
            print("Không tìm thấy học bổng!")
            return

        ma_hs = input("Mã hồ sơ: ")
        ly_do = input("Lý do đăng ký: ")

        hs = HoSoHocBong(
            ma_hs,
            sv.ma_sv,
            hb.ma_hoc_bong,
            sv.gpa,
            sv.diem_ren_luyen,
            ly_do
        )

        self.ql_xet.tao_ho_so(hs)

    # XÉT DUYỆT HỌC BỔNG
    def xet_duyet_hoc_bong(self):
        print("\n========== XÉT DUYỆT HỌC BỔNG ==========")

        self.ql_xet.hien_thi_danh_sach()

        ma_hs = input("Mã hồ sơ cần xét duyệt: ")
        hs = self.ql_xet.tim_ho_so(ma_hs)

        if hs is None:
            print("Không tìm thấy hồ sơ!")
            return

        hb = self.ql_hb.tim_hoc_bong(hs.ma_hoc_bong)

        if hb is None:
            print("Không tìm thấy học bổng!")
            return

        self.ql_xet.xet_duyet(ma_hs, hb)

    # THỐNG KÊ
    def thong_ke(self):
        tk = ThongKe()
        tk.tinh_thong_ke(
            self.ql_xet.danh_sach,
            self.ql_hb.danh_sach
        )
        tk.hien_thi()
