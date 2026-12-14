# Video Compress Tool

Công cụ GUI (Tkinter) để giảm dung lượng video bằng ffmpeg, giữ chất lượng đủ tốt để đăng YouTube.

## Yêu cầu

- Python 3.8+
- ffmpeg và ffprobe có trong `PATH` ([tải tại đây](https://ffmpeg.org/download.html))

## Cách dùng

```bash
python video_compress_tool.py
```

1. Bấm **Chọn video** (hỗ trợ `.mp4 .mkv .mov .avi`).
2. Chỉnh **CRF** (18–30, thấp = nét hơn, cao = nhẹ hơn). Mặc định 24.
3. Chọn **preset** tốc độ: `ultrafast` → `slow` (chậm hơn nhưng nén tốt hơn).
4. Bấm **Bắt đầu nén**. Kết quả lưu cùng thư mục với file gốc, hậu tố `_compressed.mp4`.

## Ghi chú kỹ thuật

- Video: H.264 (`libx264`), `yuv420p`, `+faststart` (đăng web/YouTube phát ngay).
- Audio: AAC 128k.
- Tiến trình đọc từ stderr của ffmpeg và quy đổi theo thời lượng video.
