# Hệ Thống Tổng Hợp Báo Cáo Tin Tức Tự Động (Intelligent Assistant)

Chào mừng đến với mã nguồn cốt lõi (`app`) của hệ thống Intelligent Assistant. Trợ lý này được thiết kế để tự động hóa hoàn toàn quy trình thu thập và tổng hợp tin tức hàng tuần.

## 1. Bài toán, Input và Output
- **Bài toán:** Xây dựng một trợ lý thông minh (Intelligent Assistant) giúp tiết kiệm thời gian đọc tin tức hàng ngày của người dùng bằng cách thu thập, lọc, nhóm các tin tức liên quan và tóm tắt chúng thành một bản tin duy nhất gọn gàng vào cuối mỗi tuần (tập trung vào lĩnh vực Công nghệ).
- **Input:** Các bài viết, tin tức công nghệ trên các trang báo điện tử lớn (như VnExpress, Tuổi Trẻ) được xuất bản trong vòng 7 ngày qua.
- **Output:** Một báo cáo tổng hợp hàng tuần (Weekly Report) bao gồm:
  - *Executive Summary (Tổng quan):* Tóm tắt bức tranh toàn cảnh và các xu hướng trong tuần.
  - *Trending Keywords:* Danh sách các từ khóa, chủ đề thịnh hành.
  - *Highlighted News:* Các sự kiện quan trọng nhất kèm theo tóm tắt ngắn và liên kết nguồn.

## 2. Tổng quan Workflow
Hệ thống được thiết kế theo một pipeline chuẩn từ việc thu thập đến lúc xuất báo cáo, đảm bảo dữ liệu chạy xuyên suốt từ đầu đến cuối.

![Workflow Pipeline](./assets/workflow.png)

*Luồng xử lý chính:*
1. **Crawl:** Cào dữ liệu bài viết mới nhất từ các trang báo.
2. **Process & Embed:** Trích xuất, làm sạch nội dung, loại bỏ trùng lặp và embedding văn bản thành vector.
3. **Cluster:** Phân cụm các bài viết có nội dung tương tự nhau (sử dụng thuật toán hdbscan) và loại bỏ nhiễu.
4. **Summarize (LLM):** Sử dụng Mô hình ngôn ngữ lớn (LLM) để tóm tắt các cụm, sau đó tạo báo cáo tổng hợp (Weekly Report).
5. **Report & Export:** Trả về đầu ra dưới dạng Markdown và JSON.

## 3. Công nghệ và Thư viện sử dụng
Dự án được xây dựng trên các công nghệ như:
- **Ngôn ngữ:** Python 3.11+
- **Crawl data**: feedparser, BeautifulSoup
- **Database:** MongoDB (lưu trữ nguyên bản - raw data)
- **Vector & Clustering:** FAISS (Vector Store), HDBSCAN, FlagEmbedding (Embedding)
- **LLM & Framework:** LangChain, Google Gemini API

## 4. Hướng dẫn cài đặt và chạy hệ thống

### Bước 1: Clone dự án
```bash
git clone https://github.com/KL0224/TrendingWorkflow.git
cd TrendingWorkflow

```

### Bước 2: Thiết lập cơ sở dữ liệu MongoDB
Sử dụng Docker để khởi chạy một container MongoDB nhanh chóng:
```bash
docker run -d -p 27017:27017 --name my-mongodb mongo:latest
```

### Bước 3: Thiết lập môi trường và cấu hình
Tạo một file `.env` ở thư mục gốc của dự án (cùng cấp với `main.py`) và điền các khóa API cấu hình GEMINI:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```
Chỉnh sửa nội dung file config trong thư mục app/config theo các cấu hình trên máy.

Cài đặt các thư viện cần thiết:
```bash
pip install -r requirements.txt
or 
uv sync
```

### Bước 4: Chạy Pipeline
Mọi bước trong pipeline sẽ được chạy tuần tự từ file `main.py` ở thư mục gốc:
```bash
python main.py
```

## Lời cảm ơn
Cảm ơn đã dành thời gian xem qua dự án này. Hy vọng hệ thống này có thể trình bày rõ nét và giải quyết thành công bài toán tự động hóa trong theo dõi báo chí và tin tức!

