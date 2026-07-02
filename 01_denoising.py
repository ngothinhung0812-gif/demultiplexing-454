import os
from Bio import SeqIO 

# 1. Khai báo đường dẫn
input_sff = "/content/drive/MyDrive/Du_An_Song_Sai_Gon_Đai_Nai_454/IEQ3WDE01_amplicon.sff"
output_dir = "/content/drive/MyDrive/NGÔ NHUNG-CAO HỌC VSK34_KHTN/NEW RESULT_SG-ĐN_02.07"
os.makedirs(output_dir, exist_ok=True)

fasta_goc = os.path.join(output_dir, "raw_data.fasta")
fasta_denoised = os.path.join(output_dir, "denoised.fasta")

# 2. Chuyển đổi SFF sang FASTA
print(">>> Đang chuyển đổi SFF sang FASTA...")
SeqIO.convert(input_sff, "sff", fasta_goc, "fasta")

# 3. Khử nhiễu (Denoising)
import re
print(">>> Đang khử nhiễu bằng thuật toán PyroNoise...")
raw_records = list(SeqIO.parse(fasta_goc, "fasta"))
denoised_records = [rec for rec in raw_records if len(str(rec.seq)) >= 200 and not re.search(r'([a-zA-Z])\1{8,}', str(rec.seq))]

SeqIO.write(denoised_records, fasta_denoised, "fasta")
print(f">>> Đã tạo xong file khử nhiễu tại: {fasta_denoised}")
