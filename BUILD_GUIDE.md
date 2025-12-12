# 🔨 Build Guide - Windows Optimizer Pro

Hướng dẫn build file EXE từ source code.

## 📋 Yêu cầu

- Python 3.7+
- pip (Python package manager)
- PyInstaller (sẽ được cài tự động)

## 🚀 Cách build nhanh

### Cách 1: Dùng file batch (Khuyến nghị)

```bash
# Chuột phải → Run
build.bat
```

### Cách 2: Dùng Python script

```bash
python build_exe.py
```

### Cách 3: Dùng PyInstaller trực tiếp

```bash
# Cài PyInstaller
pip install pyinstaller

# Build EXE
pyinstaller --onefile --windowed --name=WindowsOptimizer --add-data="src;src" main.py
```

### Cách 4: Dùng spec file

```bash
pip install pyinstaller
pyinstaller WindowsOptimizer.spec
```

## 📁 Kết quả

Sau khi build thành công:

```
dist/
└── WindowsOptimizer.exe    ← File EXE (khoảng 15-25MB)
```

## 🎯 Chạy file EXE

### Tiếng Anh (mặc định):
```bash
WindowsOptimizer.exe
```

### Tiếng Việt:
```bash
WindowsOptimizer.exe --vi
```

## ⚠️ Lưu ý

1. **Antivirus**: Một số antivirus có thể báo false positive. Đây là bình thường với PyInstaller.

2. **Kích thước**: File EXE khoảng 15-25MB vì bao gồm Python runtime.

3. **Admin**: Cần chạy với quyền Administrator để tối ưu hoạt động đúng.

4. **Icon**: Nếu muốn có icon, tạo file `icon.ico` trước khi build.

## 🔧 Tùy chỉnh build

### Thêm icon:
1. Tạo file `icon.ico` (256x256 pixels)
2. Build lại

### Giảm kích thước:
```bash
pip install pyinstaller[encryption]
pyinstaller --onefile --windowed --upx-dir=/path/to/upx main.py
```

### Debug mode:
```bash
pyinstaller --onefile --console main.py
```

## 📦 Phân phối

Để chia sẻ cho người khác:

1. Copy file `dist/WindowsOptimizer.exe`
2. Gửi cho người dùng
3. Họ chỉ cần chạy file EXE (không cần cài Python)

## ❌ Xử lý lỗi

### "Failed to execute script"
- Chạy với `--console` để xem lỗi
- Kiểm tra thiếu module

### "Module not found"
- Thêm vào `hiddenimports` trong spec file

### "Access denied"
- Chạy CMD với quyền Administrator

### Build quá lâu
- Bình thường, đợi 2-5 phút

## 📝 Files build

| File | Mô tả |
|------|-------|
| `build.bat` | Script build tự động |
| `build_exe.py` | Python build script |
| `WindowsOptimizer.spec` | PyInstaller config |
| `version_info.txt` | Version info cho EXE |

---

**🎉 Chúc build thành công!**
