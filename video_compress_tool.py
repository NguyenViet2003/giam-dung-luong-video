import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import subprocess
import threading
import os
import re

def choose_video():
    path = filedialog.askopenfilename(
        filetypes=[("Video files", "*.mp4 *.mkv *.mov *.avi")]
    )
    if path:
        video_path.set(path)
        output_path.set(os.path.splitext(path)[0] + "_compressed.mp4")

def compress_video():
    if not video_path.get():
        messagebox.showerror("Lỗi", "Chưa chọn video")
        return

    threading.Thread(target=run_ffmpeg, daemon=True).start()

def run_ffmpeg():
    progress_bar["value"] = 0
    status_label.config(text="⏳ Đang nén video...")

    crf = crf_value.get()
    preset = preset_value.get()

    cmd = [
        "ffmpeg",
        "-y",
        "-i", video_path.get(),
        "-map", "0:v:0",
        "-map", "0:a?",
        "-c:v", "libx264",
        "-preset", preset,
        "-crf", str(crf),
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        "-c:a", "aac",
        "-b:a", "128k",
        output_path.get()
    ]

    process = subprocess.Popen(
        cmd,
        stderr=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        text=True
    )

    duration = get_duration(video_path.get())

    for line in process.stderr:
        if "time=" in line:
            match = re.search(r"time=(\d+:\d+:\d+\.\d+)", line)
            if match:
                current = time_to_seconds(match.group(1))
                percent = min((current / duration) * 100, 100)
                progress_bar["value"] = percent

    process.wait()
    status_label.config(text="✅ Hoàn thành")
    messagebox.showinfo("Xong", "Đã nén xong video!")

def get_duration(path):
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        path
    ]
    return float(subprocess.check_output(cmd).decode().strip())

def time_to_seconds(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)

# ===== GUI =====
root = tk.Tk()
root.title("🎬 Tool Giảm Dung Lượng Video (YouTube Ready)")
root.geometry("520x330")

video_path = tk.StringVar()
output_path = tk.StringVar()
crf_value = tk.IntVar(value=24)
preset_value = tk.StringVar(value="medium")

tk.Label(root, text="Video nguồn").pack(anchor="w", padx=10)
tk.Entry(root, textvariable=video_path).pack(fill="x", padx=10)
tk.Button(root, text="📂 Chọn video", command=choose_video).pack(pady=5)

tk.Label(root, text="Chất lượng (CRF – thấp = nét)").pack(anchor="w", padx=10)
tk.Scale(root, from_=18, to=30, orient="horizontal", variable=crf_value).pack(fill="x", padx=10)

tk.Label(root, text="Preset (tốc độ)").pack(anchor="w", padx=10)
ttk.Combobox(
    root,
    textvariable=preset_value,
    values=["ultrafast", "fast", "medium", "slow"],
    state="readonly"
).pack(padx=10)

tk.Button(root, text="🚀 Bắt đầu nén", command=compress_video).pack(pady=10)

progress_bar = ttk.Progressbar(root, length=480)
progress_bar.pack(pady=5)

status_label = tk.Label(root, text="")
status_label.pack()

root.mainloop()
