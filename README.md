# 🤖 Discord Crypto Trending Bot

Dự án Bot Discord thông minh giúp theo dõi thị trường tiền điện tử thời gian thực, tích hợp dữ liệu từ API CoinGecko. Đây là công cụ hữu ích cho các cộng đồng đầu tư Crypto trên Discord.



## ✨ Tính năng chính

### 🔍 Tra cứu thủ công
- **`!menu`**: Hiển thị bảng hướng dẫn sử dụng chuyên nghiệp bằng Embed.
- **`!trending`**: Liệt kê Top 5 đồng coin đang có xu hướng tìm kiếm cao nhất toàn cầu.
- **`!price <tên_coin>`**: Xem giá hiện tại (USD) và phần trăm biến động trong 24h qua.
- **`!convert <số_lượng> <tên_coin>`**: Công cụ tính toán nhanh giá trị tài sản ra USD.

### 🚨 Radar cảnh báo tự động (Auto-Alert)
- Hệ thống tự động quét giá đồng **Bitcoin** (hoặc coin tùy chỉnh) mỗi **10 phút**.
- Tự động gửi tin nhắn cảnh báo vào kênh Discord nếu phát hiện biến động mạnh (**> 1%**).
- Phân biệt rõ ràng trạng thái **PUMP** (Tăng mạnh) và **DUMP** (Giảm sâu).

## 🛠 Yêu cầu hệ thống
- **Python**: Phiên bản 3.8 trở lên.
- **Thư viện**: `discord.py`, `requests`, `python-dotenv`.
- **Token**: Cần có Discord Bot Token từ [Discord Developer Portal](https://discord.com/developers/applications).

## 🚀 Hướng dẫn cài đặt chi tiết

### 1. Tải dự án về máy
```bash
git clone [https://github.com/Tên_Của_Bạn/discord-crypto-bot.git](https://github.com/Tên_Của_Bạn/discord-crypto-bot.git)
cd discord-crypto-bot
```
### 2. Thiết lập môi trường ảo (Khuyên dùng)
python -m venv venv

# Kích hoạt trên Windows:
.\venv\Scripts\activate

# Kích hoạt trên Mac/Linux:
source venv/bin/activate
### 3. Cài đặt các thư viện cần thiết
pip install -r requirements.txt
### 4. Cấu hình thông tin bảo mật
Tạo file .env tại thư mục gốc của dự án và điền Token của bạn:
DISCORD_TOKEN=DÁN_TOKEN_CỦA_BẠN_VÀO_ĐÂY
### 5. Cấu hình ID kênh cảnh báo
Mở file bot.py, tìm dòng sau và thay thế bằng ID kênh Discord của bạn:
ALERT_CHANNEL_ID = 123456789012345678  # Thay bằng ID kênh của bạn
### 🖥 Khởi chạy
python bot.py
### 📁 Cấu trúc thư mục
├── venv/               # Môi trường ảo (Không upload lên GitHub)
├── .env                # Chứa Token bí mật (Đã được chặn bởi .gitignore)
├── .gitignore          # Danh sách file Git cần bỏ qua
├── bot.py              # Mã nguồn chính của Bot
├── requirements.txt    # Danh sách các thư viện Python
└── README.md           # Hướng dẫn sử dụng dự án
🛡 Bảo mật & Giấy phép
Bảo mật: File .env đã được thêm vào .gitignore để đảm bảo Token không bị lộ công khai.

Giấy phép: Dự án này được mở cho mục đích học tập và cộng đồng.

Phát triển bởi [hoanghung16] - Một dự án mã nguồn mở hỗ trợ cộng đồng Crypto.
