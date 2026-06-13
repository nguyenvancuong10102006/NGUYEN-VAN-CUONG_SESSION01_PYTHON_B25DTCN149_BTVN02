from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date
raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
safe_create_dir("media_vault")
print("-------------------------------------------------------")

success_count = 0

for f in raw_files:
    print(f"[TỆP TIN: {f['filename']}]")
    upload_date = parse_and_inspect_date(f["upload_at"])

    if upload_date is None:
        print(f" + Trạng thái phân loạ:THẤT BẠI (Lõi: Định dạng ngày upload '{f['upload_at']}' không tồn tại)\n")
        continue

    blocks = calculate_disk_blocks(f["size_bytes"])
    print(f" + Dung lượng thực tế: {f['size_bytes']:,} Bytes")
    print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")

    if f["filename"].endswith(".mp3"):
        category = "audio"
    elif f["filename"].endswith(".mp4"):
        category = "video"
    else:
        category = "other"

    print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{category}')\n")
    success_count += 1

print("===============================================")
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hện thống ổn định.")
