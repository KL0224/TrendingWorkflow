# Intelligent Assistant - Tech News Weekly Summary

## 1. Giới thiệu bản thân
Xin chào, tôi là **Phạm Anh Kiệt**, hiện đang là sinh viên năm 3 tại Trường Đại học Công nghệ Thông tin (UIT).
Trong quá trình học tập, tôi đã nghiên cứu và làm việc với các lĩnh vực:
- Machine Learning (ML), Deep Learning (DL)
- Natural Language Processing (NLP), Computer Vision (CV)
- Đặc biệt, tôi có kinh nghiệm xây dựng các hệ thống RAG (Retrieval-Augmented Generation) ứng dụng **LangChain** và **LangGraph**.

**Mục tiêu của tôi:** Trở thành một **AI Engineer Intern** để có cơ hội học hỏi, trải nghiệm môi trường làm việc chuyên nghiệp, nâng cao kỹ năng thực tế và đóng góp giá trị cho công ty.

## 2. Bài Test Kỹ Thuật (Technical Test)
Dự án này được thực hiện dựa trên yêu cầu bài test kỹ thuật xây dựng một **"Intelligent Assistant"**.
**Nhiệm vụ:** Thu thập, chọn lọc và tóm tắt dữ liệu báo chí thành một bản cập nhật tin tức toàn diện trong tuần qua.

### Yêu cầu chi tiết:
- **Thu thập dữ liệu:** Từ các trang báo điện tử như VnExpress, Tuổi Trẻ
- **Chủ đề được chọn:** Công nghệ (Technology), các bài báo trong vòng 7 ngày qua.
- **Xây dựng báo cáo tổng hợp tuần bao gồm các thành phần:**
  - **Executive Summary:** Tổng quan mô tả bức tranh chung, các xu hướng nổi bật và những diễn biến đáng chú ý nhất trong tuần.
  - **Trending Keywords:** Danh sách các từ khóa quan trọng và chủ đề thịnh hành.
  - **Highlighted News:** Tổng hợp các sự kiện quan trọng nhất, bao gồm tóm tắt ngắn gọn và link nguồn.

### Yêu cầu nộp bài (Submission Guidelines):
- **Source Code:** Cung cấp link kho lưu trữ GitHub.
- **Technical Report:** Kèm theo tài liệu giải thích luồng triển khai (workflow) và kết quả đạt được (báo cáo tổng hợp tuần).

## 3. Tiến độ dự án hiện tại
- **Source Code:** Đã hoàn thiện toàn bộ end-to-end pipeline (từ bước thu thập dữ liệu, xử lý, phân cụm đến tổng hợp báo cáo bằng LLM).
- **Technical Report & Output:** Đã hoàn thiện sơ đồ workflow, báo cáo tự động (`weekly_report.md` / `.json`) cập nhật đầy đủ thông tin yêu cầu và hoàn tất nội dung file báo cáo technical.

## 4. Cấu trúc thư mục hệ thống
Dự án được cấu trúc theo dạng module hóa, giúp dễ dàng kiểm thử và kiểm soát:

```text
TrendingWorkflow/
│
├── main.py                         # Entry point để chạy end-to-end pipeline
├── requirements.txt                # Danh sách thư viện cần thiết
├── README.md                       # File giới thiệu dự án
│
├── app/                            # Thư mục mã nguồn chính (Source code)
│   ├── cluster/                    # Module phân cụm sự kiện (HDBSCAN, xử lý nhiễu)
│   ├── config/                     # Module thiết lập cấu hình
│   ├── crawler/                    # Module cào dữ liệu (từ VnExpress, Tuổi Trẻ)
│   ├── processing/                 # Làm sạch, loại bỏ trùng lặp, và tạo Embedding
│   ├── summarization/              # Module dùng LLM tóm tắt cụm và tạo lập báo cáo (Prompt, Schema, LLM)
│   ├──utils/                       # Các hàm tiện ích hỗ trợ load/save dữ liệu
│   ├──data/                        # Chứa dữ liệu đầu vào và các kết quả sinh ra
│       ├── technology_news.json    # Dữ liệu thô mới lấy từ báo
│       ├── clustered_articles.pkl  # Dữ liệu sau quá trình phân cụm (Pickle)
│       ├── cluster_summaries.json  # Các tóm tắt chi tiết của từng cụm
│       └── weekly_report.*         # Kết quả báo cáo theo tuần (JSON và Markdown)
│   └── vector_store/               # Không gian lưu trữ vector (FAISS)
│ 
├──report/                          # Thư mục lưu trữ tài liệu báo cáo kỹ thuật
│       ├── technical_report.docx   # Báo cáo chi tiết về workflow
│       └── workflow.png            # Sơ đồ Pipeline
│     
│...
└──           
```

