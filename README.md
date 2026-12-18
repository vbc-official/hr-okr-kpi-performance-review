# Triển khai đánh giá hiệu suất KPI/OKR nhân sự định kỳ

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-okr-kpi-performance-review` | **Giấy phép:** MIT

Thiết kế quy trình và bộ công cụ đánh giá hiệu suất nhân sự định kỳ theo KPI hoặc OKR (kết hợp đánh giá năng lực), gắn kết kết quả đánh giá với thưởng hiệu suất, tăng lương và làm căn cứ pháp lý hợp lệ theo BLLĐ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Triển khai đánh giá hiệu suất KPI/OKR nhân sự định kỳ** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi xây dựng chu kỳ đánh giá hiệu suất hàng quý, 6 tháng hoặc cuối năm cho toàn doanh nghiệp.
- Khi cần phân biệt cách dùng KPI (đo lường hiệu suất vận hành) và OKR (mục tiêu đột phá, định hướng).
- Khi cần chuẩn hóa Quy chế đánh giá mức độ hoàn thành công việc làm cơ sở xét thưởng, nâng lương hoặc xử lý nhân sự không đạt yêu cầu.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-okr-kpi-performance-review` để thực hiện: Triển khai đánh giá hiệu suất KPI/OKR nhân sự định kỳ."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Triển khai đánh giá hiệu suất KPI/OKR nhân sự định kỳ."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Triển khai đánh giá hiệu suất KPI/OKR nhân sự định kỳ."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Lao động 2019 (Điều 36 khoản 1 điểm a: NSDLĐ phải ban hành quy chế đánh giá mức độ hoàn thành công việc sau khi tham khảo ý kiến đại diện NLĐ tại cơ sở).
- Khung quản trị mục tiêu SMART, KPI (Key Performance Indicators) và OKR (Objectives & Key Results).
- Thông tư 96/2015/TT-BTC (căn cứ chi thưởng hiệu suất hợp lệ được trừ khi tính thuế TNDN).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Chu kỳ và đối tượng đánh giá** | Đánh giá theo tháng, quý hay năm; áp dụng cho khối Kinh doanh, Vận hành hay Hỗ trợ. |
| **Mục tiêu công ty / phòng ban** | Các chỉ tiêu chiến lược cấp công ty cần phân rã xuống từng vị trí. |
| **Tỷ trọng đánh giá** | Tỷ lệ kết hợp giữa Kết quả công việc (KPI/OKR, thường 70-80%) và Năng lực/Thái độ (20-30%). |
| **Chính sách gắn kết kết quả** | Quy tắc xếp loại (A/B/C/D hoặc 1-5) tương ứng với hệ số thưởng, xét tăng lương hoặc kế hoạch cải thiện hiệu suất (PIP). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Chu kỳ và đối tượng đánh giá": "<Đánh giá theo tháng, quý hay năm; áp dụng cho kh>",
  "Mục tiêu công ty / phòng ban": "<Các chỉ tiêu chiến lược cấp công ty cần phân rã >",
  "Tỷ trọng đánh giá": "<Tỷ lệ kết hợp giữa Kết quả công việc (KPI/OKR, t>",
  "Chính sách gắn kết kết quả": "<Quy tắc xếp loại (A/B/C/D hoặc 1-5) tương ứng vớ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thiết lập mục tiêu đầu kỳ (Goal Setting)
  - Phân rã mục tiêu từ cấp Công ty -> Phòng ban -> Cá nhân; đảm bảo mỗi chỉ tiêu KPI đạt chuẩn SMART hoặc mỗi Objective có 3-5 Key Results đo lường được.
  - Lập Phiếu giao chỉ tiêu có chữ ký/xác nhận của cả quản lý trực tiếp và nhân viên ngay từ đầu kỳ.

### Bước 2: Theo dõi giữa kỳ và phản hồi liên tục (Check-in)
  - Tổ chức rà soát tiến độ giữa kỳ (Mid-cycle Review) để điều chỉnh mục tiêu nếu bối cảnh kinh doanh thay đổi đột ngột.
  - Lưu lại biên bản trao đổi khi nhân viên có dấu hiệu chậm tiến độ để làm bằng chứng hỗ trợ kịp thời.

### Bước 3: Thực hiện đánh giá cuối kỳ đa chiều
  - Bước 1: Nhân viên tự đánh giá (Self-review) kèm dẫn chứng số liệu hoàn thành.
  - Bước 2: Quản lý trực tiếp đánh giá, đối chiếu số liệu thực tế và chấm điểm theo thang chuẩn.
  - Bước 3: Hiệu chỉnh điểm (Calibration) giữa các phòng ban cùng cấp để đảm bảo công bằng, tránh tình trạng nơi chấm lỏng nơi chấm chặt.

### Bước 4: Tổ chức buổi trao đổi kết quả 1-on-1 và xử lý sau đánh giá
  - Quản lý trao đổi trực tiếp kết quả, ghi nhận điểm mạnh và điểm cần cải thiện với nhân viên.
  - Chuyển kết quả xếp loại sang tính thưởng/nâng lương; đối với nhân sự xếp loại không đạt, kích hoạt Kế hoạch cải thiện hiệu suất (PIP - Performance Improvement Plan) trong 30-60 ngày.

### Bước 5: Hoàn thiện tính pháp lý của Quy chế đánh giá
  - Tham khảo ý kiến của tổ chức đại diện NLĐ tại cơ sở (nếu có) khi ban hành Quy chế đánh giá mức độ hoàn thành công việc.
  - Lưu trữ đầy đủ phiếu giao mục tiêu, biên bản đánh giá và kết quả PIP để đảm bảo căn cứ pháp lý vững chắc.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Điểm hiệu suất tổng = (Điểm KPI/OKR x 70%-80%) + (Điểm Năng lực & Tuân thủ x 20%-30%).
- Quy tắc phân biệt: Không gắn trực tiếp 100% thưởng/phạt vào OKR tham vọng (stretch goals) vì sẽ khiến nhân viên đặt mục tiêu thấp an toàn; nên dùng KPI hoặc đánh giá tổng hợp để tính thưởng.
- Điều kiện pháp lý đơn phương chấm dứt do không hoàn thành công việc: Phải có Quy chế đánh giá đã tham khảo ý kiến đại diện NLĐ và chứng minh nhân viên 'thường xuyên không hoàn thành công việc' (ít nhất 2 lần đánh giá không đạt liên tiếp hoặc theo quy định cụ thể trong Quy chế).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đặt quá nhiều KPI (10-15 chỉ số/người) gây phân tán nguồn lực và khó theo dõi.
- [!] Đánh giá dựa trên cảm tính cuối năm mà không có số liệu đầu kỳ hay phản hồi giữa kỳ.
- [!] Dùng kết quả đánh giá không đạt để cho nghỉ việc ngay nhưng Quy chế đánh giá chưa từng được công bố hoặc thiếu chữ ký xác nhận giao chỉ tiêu đầu kỳ.

### Checklist đầu ra bắt buộc
- [ ] Quy chế đánh giá mức độ hoàn thành công việc chuẩn BLLĐ 2019.
- [ ] Mẫu Phiếu giao và đánh giá KPI/OKR (bao gồm phần Tự đánh giá, Quản lý đánh giá và Xếp loại).
- [ ] Hướng dẫn tổ chức buổi họp Hiệu chỉnh điểm (Calibration) và trao đổi 1-on-1.
- [ ] Mẫu Kế hoạch cải thiện hiệu suất (PIP) cho nhân sự chưa đạt yêu cầu.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-okr-kpi-performance-review.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-okr-kpi-performance-review` (Windows) hoặc `~/.gemini/config/plugins/hr-okr-kpi-performance-review` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-okr-kpi-performance-review/` vào `.agents/skills/hr-okr-kpi-performance-review` hoặc `.claude/skills/hr-okr-kpi-performance-review`.

### Cấu trúc tệp trong Repository
```text
hr-okr-kpi-performance-review/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-okr-kpi-performance-review/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
