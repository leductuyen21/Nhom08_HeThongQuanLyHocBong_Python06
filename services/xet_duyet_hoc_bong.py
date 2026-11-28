
from models.ho_so_hoc_bong import HoSoHocBong
from services.xu_ly_du_lieu import XuLyDuLieu


class XetDuyetHocBong:
    def __init__(self):
        self.danh_sach = []
        self.duong_dan = "data/ho_so.json"
        self.doc_du_lieu()

    # Đọc danh sách hồ sơ
    def doc_du_lieu(self):
        du_lieu = XuLyDuLieu.doc_json(self.duong_dan)
        self.danh_sach = [
            HoSoHocBong.from_dict(item) for item in du_lieu
        ]

    # Lưu danh sách hồ sơ
    def luu_du_lieu(self):
        du_lieu = [hs.to_dict() for hs in self.danh_sach]
        XuLyDuLieu.ghi_json(self.duong_dan, du_lieu)

    # Tạo hồ sơ đăng ký
    def tao_ho_so(self, ho_so):
        for hs in self.danh_sach:
            if hs.ma_ho_so == ho_so.ma_ho_so:
                print("Mã hồ sơ đã tồn tại!")
                return False

        self.danh_sach.append(ho_so)
        self.luu_du_lieu()
        print("Tạo hồ sơ thành công!")
        return True

    # Tìm hồ sơ
    def tim_ho_so(self, ma_ho_so):
        for hs in self.danh_sach:
            if hs.ma_ho_so == ma_ho_so:
                return hs
        return None

    # Kiểm tra điều kiện học bổng
    def kiem_tra_dieu_kien(self, ho_so, hoc_bong):
        if ho_so.gpa < hoc_bong.gpa_toi_thieu:
            return False

        if ho_so.diem_ren_luyen < hoc_bong.diem_ren_luyen_toi_thieu:
            return False

        return True

    # Xét duyệt hồ sơ
    def xet_duyet(self, ma_ho_so, hoc_bong):
        ho_so = self.tim_ho_so(ma_ho_so)

        if ho_so is None:
            print("Không tìm thấy hồ sơ!")
            return False

        if ho_so.trang_thai != "Chờ xét duyệt":
            print("Hồ sơ này đã được xử lý!")
            return False

        if self.kiem_tra_dieu_kien(ho_so, hoc_bong):
            ho_so.trang_thai = "Đã duyệt"
            ho_so.ghi_chu = "Sinh viên đủ điều kiện nhận học bổng."
            print("Hồ sơ đã được duyệt!")
        else:
            ho_so.trang_thai = "Từ chối"
            ho_so.ghi_chu = "Sinh viên không đủ điều kiện nhận học bổng."
            print("Hồ sơ bị từ chối!")

        self.luu_du_lieu()
        return True

    # Hiển thị danh sách hồ sơ
    def hien_thi_danh_sach(self):
        if not self.danh_sach:
            print("Danh sách hồ sơ trống!")
            return

        for hs in self.danh_sach:
            hs.hien_thi()
            print("------------------------")
