from storage.disk_manager import (
    calculate_disk_blocks
)
from storage.io_helper import (
    safe_create_dir
)
from analytics.time_validator import (
    parse_and_inspect_date
)


media_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    }
]


def determine_category(filename):

    if filename.endswith(".mp3"):
        return "audio"

    if filename.endswith(".mp4"):
        return "video"

    return "unknown"


def main():

    print(
        "======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======"
    )

    safe_create_dir("media_vault/audio")
    safe_create_dir("media_vault/video")

    print(
        "[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất."
    )

    print("-" * 75)

    success_count = 0

    for media_file in media_files:

        print(
            f"\n[TỆP TIN: {media_file['filename']}]"
        )

        upload_date = parse_and_inspect_date(
            media_file["upload_at"]
        )

        if upload_date is None:

            print(
                f" + Trạng thái phân loại: 🔴 THẤT BẠI "
                f"(Lỗi: Định dạng ngày upload "
                f"'{media_file['upload_at']}' không tồn tại)"
            )

            continue

        disk_blocks = calculate_disk_blocks(
            media_file["size_bytes"]
        )

        media_category = determine_category(
            media_file["filename"]
        )

        print(
            f" + Dung lượng thực tế: "
            f"{media_file['size_bytes']:,} Bytes"
        )

        print(
            f" + Số khối phân vùng (4KB Block): "
            f"{disk_blocks} Blocks"
        )

        print(
            f" + Trạng thái phân loại: "
            f"🟢 HỢP LỆ "
            f"(Lưu trữ vào thư mục "
            f"'{media_category}')"
        )

        success_count += 1
    print("=" * 56)
    print(
        f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý "
        f"{success_count}/{len(media_files)} "
        f"tệp tin thành công. "
        f"Hệ thống ổn định."
    )

if __name__ == "__main__":
    main()