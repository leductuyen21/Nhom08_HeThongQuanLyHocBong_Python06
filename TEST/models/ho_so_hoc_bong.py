class HoSoHocBong:
    def __init__(self, ma_ho_so, ma_sv, ma_hoc_bong,
                 gpa, diem_ren_luyen, ly_do,
                 trang_thai="Chờ xét duyệt", ghi_chu=""):

        self.ma_ho_so = ma_ho_so
        self.ma_sv = ma_sv
        self.ma_hoc_bong = ma_hoc_bong
        self.gpa = gpa
        self.diem_ren_luyen = diem_ren_luyen
        self.ly_do = ly_do
        self.trang_thai = trang_thai
        self.ghi_chu = ghi_chu

    # Hiển thị thông tin hồ sơ
    def hien_thi(self):
        print("Mã hồ sơ:", self.ma_ho_so)
        print("Mã sinh viên:", self.ma_sv)
        print("Mã học bổng:", self.ma_hoc_bong)
        print("GPA:", self.gpa)
        print("Điểm rèn luyện:", self.diem_ren_luyen)
        print("Lý do:", self.ly_do)
        print("Trạng thái:", self.trang_thai)
        print("Ghi chú:", self.ghi_chu)

    # Chuyển đối tượng thành dictionary
    def to_dict(self):
        return {
            "ma_ho_so": self.ma_ho_so,
            "ma_sv": self.ma_sv,
            "ma_hoc_bong": self.ma_hoc_bong,
            "gpa": self.gpa,
            "diem_ren_luyen": self.diem_ren_luyen,
            "ly_do": self.ly_do,
            "trang_thai": self.trang_thai,
            "ghi_chu": self.ghi_chu
        }

    # Chuyển dictionary thành đối tượng
    @staticmethod
    def from_dict(data):
        return HoSoHocBong(
            data["ma_ho_so"],
            data["ma_sv"],
            data["ma_hoc_bong"],
            data["gpa"],
            data["diem_ren_luyen"],
            data["ly_do"],
            data.get("trang_thai", "Chờ xét duyệt"),
            data.get("ghi_chu", "")
        )