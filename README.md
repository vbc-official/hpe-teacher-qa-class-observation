# Kiểm soát chất lượng giảng dạy, dự giờ và đánh giá giáo viên

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Kho độc lập:** `vbc-official/hpe-teacher-qa-class-observation` | **Giấy phép:** MIT

Xây dựng hệ thống đảm bảo chất lượng giảng dạy (Academic QA) thông qua quy trình dự giờ định kỳ/đột xuất (Class Observation), chấm điểm theo Rubric sư phạm, khảo sát học viên và kế hoạch bồi dưỡng giáo viên.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm soát chất lượng giảng dạy, dự giờ và đánh giá giáo viên** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trung tâm đào tạo hoặc trường học có nhiều giáo viên cơ hữu/thỉnh giảng và cần đảm bảo chất lượng đồng đều giữa các lớp học.
- Tỷ lệ học viên đánh giá hài lòng thấp, điểm thi đầu ra sụt giảm hoặc học viên phản ánh giảng viên dạy lệch giáo trình.
- Cần thiết lập cơ chế đánh giá KPI giáo viên công bằng để xét tăng lương, gia hạn hợp đồng hoặc đào tạo nâng cao.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hpe-teacher-qa-class-observation` để thực hiện: Kiểm soát chất lượng giảng dạy, dự giờ và đánh giá giáo viên."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm soát chất lượng giảng dạy, dự giờ và đánh giá giáo viên."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm soát chất lượng giảng dạy, dự giờ và đánh giá giáo viên."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Chuẩn nghề nghiệp giáo viên và quy định về kiểm định chất lượng giáo dục (Thông tư 20/2018/TT-BGDĐT, Thông tư 21/2018/TT-BGDĐT).
- Khung đánh giá giảng dạy quốc tế (như Danielson Framework for Teaching hoặc CELTA Observation Criteria).
- Mô hình đánh giá hiệu quả đào tạo Kirkpatrick (Cấp độ 1: Phản ứng học viên - Cấp độ 2: Kết quả học tập).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Đề cương & Giáo án chuẩn** | Khung chương trình, chuẩn đầu ra từng buổi và tài liệu giảng dạy chuẩn của tổ chức. |
| **Lịch dạy & Danh sách giáo viên** | Lịch phân công giảng dạy, thâm niên giáo viên (mới tuyển vs kỳ cựu) và phản hồi học viên hiện có. |
| **Dữ liệu học tập của lớp** | Tỷ lệ chuyên cần, tỷ lệ nộp bài tập và điểm kiểm tra giữa kỳ/cuối kỳ của các lớp giáo viên đang phụ trách. |
| **Chính sách nhân sự học thuật** | Quy định thưởng phạt, lộ trình đào tạo nội bộ (PD - Professional Development) và tái ký hợp đồng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Đề cương & Giáo án chuẩn": "<Khung chương trình, chuẩn đầu ra từng buổi và tà>",
  "Lịch dạy & Danh sách giáo viên": "<Lịch phân công giảng dạy, thâm niên giáo viên (m>",
  "Dữ liệu học tập của lớp": "<Tỷ lệ chuyên cần, tỷ lệ nộp bài tập và điểm kiểm>",
  "Chính sách nhân sự học thuật": "<Quy định thưởng phạt, lộ trình đào tạo nội bộ (P>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thiết lập Bảng tiêu chí Dự giờ (Observation Rubric)
  - Xây dựng Rubric chấm điểm thang 1-4 hoặc 1-5 gồm 5 nhóm tiêu chí: Chuẩn bị bài & Bám sát mục tiêu (20%); Kỹ thuật sư phạm & Tương tác lớp học (30%); Quản lý lớp & Thời gian (20%); Sửa lỗi & Phản hồi học viên (20%); Tác phong & Công cụ (10%).
  - Công bố công khai bộ tiêu chí Rubric cho toàn bộ giáo viên ngay từ khi tuyển dụng để đảm bảo minh bạch.

### Bước 2: Lập lịch Dự giờ phân tầng theo rủi ro và thâm niên
  - Giáo viên mới (trong 3 tháng thử việc): dự giờ ít nhất 2 lần (1 lần báo trước, 1 lần đột xuất qua camera/trực tiếp).
  - Giáo viên chính thức: dự giờ định kỳ 1 lần/học kỳ hoặc 1 lần/khóa; dự giờ đột xuất ngay khi lớp có chỉ số hài lòng học viên (CSAT) < 4.0/5.0 hoặc tỷ lệ nghỉ học > 20%.

### Bước 3: Thực hiện Dự giờ và Phản hồi phát triển (Post-Observation Feedback)
  - Người dự giờ (Academic Manager/Head Teacher) ngồi cuối lớp hoặc xem bản ghi hình lớp online, ghi chép bằng chứng hành vi thực tế (Evidence-based) thay vì nhận xét cảm tính.
  - Tổ chức buổi họp 1-1 trong vòng 48 giờ sau dự giờ theo mô hình 'Sandwich/Glow & Grow': giáo viên tự đánh giá trước -> ghi nhận 2-3 điểm mạnh -> chỉ rõ 1-2 điểm cần cải thiện kèm giải pháp cụ thể.

### Bước 4: Tổng hợp Đánh giá 360 độ (Dự giờ + Học viên + Kết quả đầu ra)
  - Kết hợp điểm Dự giờ (40%) + Khảo sát học viên ẩn danh (30%) + Kết quả đạt chuẩn đầu ra & Chuyên cần của lớp (30%) để tính điểm chất lượng giáo viên.
  - Phân loại giáo viên thành 3 nhóm: Xuất sắc (làm Mentor/đào tạo lại), Đạt chuẩn, Cần cải thiện (PIP).

### Bước 5: Triển khai Kế hoạch cải thiện (PIP) và Đào tạo chuyên môn (PD)
  - Với giáo viên dưới ngưỡng chuẩn, lập Kế hoạch cải thiện hiệu suất (PIP) trong 30 ngày kèm người hướng dẫn (Coach) và lịch dự giờ lại.
  - Tổng hợp các lỗi sư phạm phổ biến nhất toàn trung tâm để tổ chức Workshop đào tạo nội bộ định kỳ hàng quý.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Điểm chất lượng giáo viên tổng hợp = 0.40 x Điểm Dự giờ + 0.30 x Điểm Khảo sát học viên (quy đổi) + 0.30 x Tỷ lệ học viên đạt chuẩn đầu ra & duy trì lớp.
- Quy tắc dự giờ công bằng: Phải dựa trên bằng chứng quan sát cụ thể (ví dụ: 'Giảng viên nói chiếm 80% thời gian buổi học, chỉ gọi 2/15 học viên phát biểu') thay vì nhận xét chung chung.
- Thời hạn phản hồi sau dự giờ <= 48 giờ để giáo viên kịp thời điều chỉnh ngay cho các buổi học tiếp theo.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ đánh giá giáo viên dựa trên cảm nhận 'vui tính' của học viên mà bỏ qua việc kiểm tra giáo viên có dạy đúng chuẩn đầu ra hay không.
- [!] Dự giờ chỉ để 'bắt lỗi' và trừ lương mà không có hướng dẫn cách sửa, khiến giáo viên đối phó bằng cách diễn kịch trong buổi dự giờ báo trước.
- [!] Không thu thập khảo sát học viên ẩn danh giữa khóa mà đợi đến cuối khóa mới khảo sát thì đã quá muộn để cứu vãn trải nghiệm lớp học.

### Checklist đầu ra bắt buộc
- [ ] Bảng tiêu chí Dự giờ sư phạm (Observation Rubric) chấm điểm định lượng 5 nhóm năng lực.
- [ ] Biểu mẫu Ghi chép dự giờ và Biên bản phản hồi 1-1 (Post-Observation Form).
- [ ] Bộ câu hỏi Khảo sát chất lượng lớp học giữa khóa và cuối khóa (ẩn danh, ngắn gọn 5 câu).
- [ ] Mẫu Kế hoạch cải thiện giảng dạy (PIP 30 ngày) và ma trận tính điểm KPI giáo viên.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hpe-teacher-qa-class-observation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hpe-teacher-qa-class-observation` (Windows) hoặc `~/.gemini/config/plugins/hpe-teacher-qa-class-observation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hpe-teacher-qa-class-observation/` vào `.agents/skills/hpe-teacher-qa-class-observation` hoặc `.claude/skills/hpe-teacher-qa-class-observation`.

### Cấu trúc tệp trong Repository
```text
hpe-teacher-qa-class-observation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hpe-teacher-qa-class-observation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
