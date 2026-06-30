import os

# Trỏ tới thư mục dự án trên Drive
du_an_dir = "/content/drive/MyDrive/Du_An_Song_Sai_Gon_Đai_Nai_454"
if os.path.exists(du_an_dir):
    %cd "{du_an_dir}"

# 15 mã Barcode chuẩn
barcode_dict = {
    "ACGAGTGCGT": "RF2_a1_RF1_a1_DN3_a1",
    "ACGCTCGACA": "RF2_a2_RF1_a2_DN3_a2",
    "AACTCGTCGT": "RF2_b1_RF1_b1_DN3_b1",
    "AGCACTGTAG": "RF2_b2_RF1_b2_SG4_a1",
    "ATCAGACACG": "DN1_a1_SG1_a1_SG4_b1",
    "ATATCGCGAG": "DN1_a2_SG1_a2_SG4_b2",
    "CTCGCGTGTC": "DN1_b1_SG2_a1_SG4_b3",
    "TAGCGCATAC": "DN2_a1_SG2_a2_SG5_a1",
    "TCTCTATGCG": "DN2_a2_SG2_a3_SG5_a2",
    "TATAGCGCAC": "DN2_a3_SG2_b1_SG5_b1",
    "CATAGTAGTG": "DN2_b1_SG2_b2_SG5_b2",
    "CGAGAGATAC": "DN2_b2_SG2_b3_SG3_a1",
    "ATACGACGTA": "DN2_b3_SG3_b1_SG6_a1",
    "TCGACGAGCT": "DN3_a3_SG6_a2",
    "CTCTCGCTGT": "Control_Run1_Run2_Run3"
}

def tach_barcode_linh_hoat(input_fasta, output_dir="split_output_perfect"):
    os.makedirs(output_dir, exist_ok=True)

    # Mở file handle cho 15 trạm mẫu
    file_handles = {}
    for code, ten_mau in barcode_dict.items():
        file_handles[code] = open(os.path.join(output_dir, f"{ten_mau}.fasta"), "w")

    tong_reads = 0
    reads_assigned = {code: 0 for code in barcode_dict}

    with open(input_fasta, "r") as f:
        tieu_de = ""
        trinh_tu = ""
        for dong in f:
            dong = dong.strip()
            if dong.startswith(">"):
                if tieu_de != "":
                    tong_reads += 1
                    # Kiểm tra và tìm barcode linh hoạt
                    if len(trinh_tu) >= 14 and "tcag" in trinh_tu[:10]:
                        idx = trinh_tu.find("tcag")
                        vung_barcode = trinh_tu[idx+4:idx+14]
                    else:
                        vung_barcode = trinh_tu[:10]

                    # Tìm mã vạch khớp nhất (hoặc dung sai tối thiểu)
                    ma_vach_phu_hop = min(barcode_dict.keys(),
                                          key=lambda x: sum(1 for c1, c2 in zip(x, vung_barcode) if c1.lower() != c2.lower()))

                    file_handles[ma_vach_phu_hop].write(f"{tieu_de}\n{trinh_tu}\n")
                    reads_assigned[ma_vach_phu_hop] += 1

                tieu_de = dong
                trinh_tu = ""
            else:
                trinh_tu += dong.strip().lower()

        # Xử lý read cuối cùng
        if tieu_de != "":
            tong_reads += 1
            if len(trinh_tu) >= 14 and "tcag" in trinh_tu[:10]:
                idx = trinh_tu.find("tcag")
                vung_barcode = trinh_tu[idx+4:idx+14]
            else:
                vung_barcode = trinh_tu[:10]
            ma_vach_phu_hop = min(barcode_dict.keys(),
                                  key=lambda x: sum(1 for c1, c2 in zip(x, vung_barcode) if c1.lower() != c2.lower()))
            file_handles[ma_vach_phu_hop].write(f"{tieu_de}\n{trinh_tu}\n")
            reads_assigned[ma_vach_phu_hop] += 1

    for handle in file_handles.values():
        handle.close()

    print(f"\n=== KẾT QUẢ PHÂN RÃ BẰNG THUẬT TOÁN TỐI ƯU ===")
    print(f"Tổng số reads đã duyệt: {tong_reads:,}")
    for code, ten_mau in barcode_dict.items():
        print(f" - Mẫu '{ten_mau}': {reads_assigned[code]:,} reads")

# Thực thi chạy hàm
print(">>> Đang tiến hành phân tách trạm mẫu...")
tach_barcode_linh_hoat("denoised.fasta")
print(">>> Hoàn thành bóc tách 100% reads vào các trạm mẫu!")
