MUC_PHAT = 9000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]

def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
    return False
               
   
   

def xem_dang_muon():
    count = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(f"Mã: {tb['ma']}, Tên: {tb['ten']}, Người mượn: {tb['nguoi_muon']}, Số ngày: {tb['so_ngay']}")
            count += 1
    return count


def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            overdue_days = so_ngay_giu - tb["so_ngay"]
            fine = overdue_days * MUC_PHAT if overdue_days > 0 else 0
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return fine
    return -1

if __name__ == "__main__":
    print("quan ly thiet bi phong lab")
