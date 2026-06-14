# Meeting Insight Agent

AI Chief of Staff — tự động làm sạch transcript ASR và tạo báo cáo điều hành từ cuộc họp.

---

## Quy trình

```
Transcript thô (ASR)
       │
       ▼
┌─────────────────────────────┐
│  Phần A — Transcript Cleaner│  Làm sạch lỗi ASR, gán speaker,
│  (tự động trong Phase 1)    │  phát hiện gap timestamp
└────────────┬────────────────┘
             │ Transcript sạch
             ▼
┌─────────────────────────────┐
│  Giai đoạn 1 — Phân tích   │  Nội bộ (không hiển thị)
│  nội bộ                     │  Xác định chủ đề, action items, gaps
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│  Giai đoạn 2 — Preview &   │  Hiển thị chủ đề chính, action items
│  Trao đổi                   │  dự kiến, điểm chưa rõ → hỏi xác nhận
└────────────┬────────────────┘
             │ Người dùng xác nhận
             ▼
┌─────────────────────────────┐
│  Giai đoạn 3 — Báo cáo     │  9 sections đầy đủ + Memo
│  hoàn chỉnh                 │
└─────────────────────────────┘
             │
             ▼
     meeting_report.md
```

**Output bao gồm 9 sections:**
1. Meeting Metadata
2. Executive Summary
3. Nội dung thảo luận chi tiết (theo từng chủ đề)
4. Key Decisions
5. Action Items (với owner, deadline, priority)
6. Stakeholder Summary
7. Risks & Blockers
8. Follow-up Meeting
9. Memo for Management

---

## Cài đặt

### Yêu cầu
- Python 3.11+
- Anthropic API key ([lấy tại đây](https://console.anthropic.com))

### Bước 1 — Cài thư viện

```bash
pip install -r requirements.txt
```

### Bước 2 — Cấu hình API key

Tạo file `.env` trong cùng thư mục:

```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxx
```

---

## Sử dụng

### Chế độ tương tác (khuyến nghị)

```bash
python agent.py
```

Agent sẽ hỏi metadata, nhận transcript qua paste, rồi chạy qua 3 giai đoạn.

### Load transcript từ file

```bash
python agent.py --transcript path/to/transcript.txt
```

### Lưu báo cáo ra file

```bash
python agent.py --transcript transcript.txt --output report.md
```

### Bỏ qua Phase 2 (xuất thẳng báo cáo)

```bash
python agent.py --transcript transcript.txt --skip-preview --output report.md
```

### Chọn model khác

```bash
python agent.py --model claude-opus-4-8
```

### Tất cả options

```
--transcript, -t    Path tới file transcript (.txt)
--output, -o        Path lưu báo cáo (.md)
--skip-preview      Bỏ qua Phase 2, xuất thẳng
--model, -m         Model Claude (default: claude-sonnet-4-6)
--no-metadata       Bỏ qua bước nhập metadata
```

---

## Chạy bằng Docker

### Build image

```bash
docker build -t meeting-insight-agent .
```

### Chạy interactive

```bash
docker run -it \
  -e ANTHROPIC_API_KEY=sk-ant-xxx \
  meeting-insight-agent
```

### Chạy với file transcript và lưu kết quả

```bash
docker run -it \
  -e ANTHROPIC_API_KEY=sk-ant-xxx \
  -v $(pwd)/transcripts:/data \
  meeting-insight-agent \
  --transcript /data/meeting.txt \
  --output /data/report.md \
  --skip-preview
```

---

## Cấu trúc file

```
Meeting Insight Agent/
├── CLAUDE.md           # System prompt (Transcript Cleaner + Meeting Insight Agent)
├── agent.py            # CLI agent chính
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container deployment
├── README.md           # Tài liệu này
└── .env                # API key (tạo thủ công, không commit)
```

---

## Lưu ý kỹ thuật

- **Model mặc định:** `claude-sonnet-4-6` — cân bằng tốc độ và chất lượng
- **Max tokens:** 8192 per response
- **Streaming:** Output hiển thị realtime trong terminal
- **Multi-turn:** Agent giữ toàn bộ lịch sử hội thoại để refine sau khi xuất báo cáo
- **ASR support:** Xử lý đặc biệt cho transcript Teams/Zoom chỉ có 1 speaker label

---

## Ví dụ metadata input

```
Tên cuộc họp: Monthly CEO Review — Soundbox
Ngày họp: 29/05/2025
Người tham dự: CEO - Chi (Chill) / Tuấn Anh - BD / Quốc Anh - Data / Jason - Tech / Sang - Ops / Tân - PM / Phôi Ngọc - CS / Hạ Anh - Marketing / Lộc - Finance / Sơn - Biz Solution
Agenda: Active merchant metrics, settlement behavior, AI adoption plan
Glossary: mer = merchant, A30/A60/A90 = active trong 30/60/90 ngày, BO = PO, Best Express = đơn vị vận chuyển
```
