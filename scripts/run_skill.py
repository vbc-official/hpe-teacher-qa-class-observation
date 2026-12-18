#!/usr/bin/env python3
"""Python runner and input validator for hpe-teacher-qa-class-observation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "366",
  "slug": "hpe-teacher-qa-class-observation",
  "title": "Kiểm soát chất lượng giảng dạy, dự giờ và đánh giá giáo viên",
  "description": "Xây dựng hệ thống đảm bảo chất lượng giảng dạy (Academic QA) thông qua quy trình dự giờ định kỳ/đột xuất (Class Observation), chấm điểm theo Rubric sư phạm, khảo sát học viên và kế hoạch bồi dưỡng giáo viên.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Đề cương & Giáo án chuẩn",
      "detail": "Khung chương trình, chuẩn đầu ra từng buổi và tài liệu giảng dạy chuẩn của tổ chức."
    },
    {
      "field": "Lịch dạy & Danh sách giáo viên",
      "detail": "Lịch phân công giảng dạy, thâm niên giáo viên (mới tuyển vs kỳ cựu) và phản hồi học viên hiện có."
    },
    {
      "field": "Dữ liệu học tập của lớp",
      "detail": "Tỷ lệ chuyên cần, tỷ lệ nộp bài tập và điểm kiểm tra giữa kỳ/cuối kỳ của các lớp giáo viên đang phụ trách."
    },
    {
      "field": "Chính sách nhân sự học thuật",
      "detail": "Quy định thưởng phạt, lộ trình đào tạo nội bộ (PD - Professional Development) và tái ký hợp đồng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết lập Bảng tiêu chí Dự giờ (Observation Rubric)",
      "actions": [
        "Xây dựng Rubric chấm điểm thang 1-4 hoặc 1-5 gồm 5 nhóm tiêu chí: Chuẩn bị bài & Bám sát mục tiêu (20%); Kỹ thuật sư phạm & Tương tác lớp học (30%); Quản lý lớp & Thời gian (20%); Sửa lỗi & Phản hồi học viên (20%); Tác phong & Công cụ (10%).",
        "Công bố công khai bộ tiêu chí Rubric cho toàn bộ giáo viên ngay từ khi tuyển dụng để đảm bảo minh bạch."
      ]
    },
    {
      "stepTitle": "Lập lịch Dự giờ phân tầng theo rủi ro và thâm niên",
      "actions": [
        "Giáo viên mới (trong 3 tháng thử việc): dự giờ ít nhất 2 lần (1 lần báo trước, 1 lần đột xuất qua camera/trực tiếp).",
        "Giáo viên chính thức: dự giờ định kỳ 1 lần/học kỳ hoặc 1 lần/khóa; dự giờ đột xuất ngay khi lớp có chỉ số hài lòng học viên (CSAT) < 4.0/5.0 hoặc tỷ lệ nghỉ học > 20%."
      ]
    },
    {
      "stepTitle": "Thực hiện Dự giờ và Phản hồi phát triển (Post-Observation Feedback)",
      "actions": [
        "Người dự giờ (Academic Manager/Head Teacher) ngồi cuối lớp hoặc xem bản ghi hình lớp online, ghi chép bằng chứng hành vi thực tế (Evidence-based) thay vì nhận xét cảm tính.",
        "Tổ chức buổi họp 1-1 trong vòng 48 giờ sau dự giờ theo mô hình 'Sandwich/Glow & Grow': giáo viên tự đánh giá trước -> ghi nhận 2-3 điểm mạnh -> chỉ rõ 1-2 điểm cần cải thiện kèm giải pháp cụ thể."
      ]
    },
    {
      "stepTitle": "Tổng hợp Đánh giá 360 độ (Dự giờ + Học viên + Kết quả đầu ra)",
      "actions": [
        "Kết hợp điểm Dự giờ (40%) + Khảo sát học viên ẩn danh (30%) + Kết quả đạt chuẩn đầu ra & Chuyên cần của lớp (30%) để tính điểm chất lượng giáo viên.",
        "Phân loại giáo viên thành 3 nhóm: Xuất sắc (làm Mentor/đào tạo lại), Đạt chuẩn, Cần cải thiện (PIP)."
      ]
    },
    {
      "stepTitle": "Triển khai Kế hoạch cải thiện (PIP) và Đào tạo chuyên môn (PD)",
      "actions": [
        "Với giáo viên dưới ngưỡng chuẩn, lập Kế hoạch cải thiện hiệu suất (PIP) trong 30 ngày kèm người hướng dẫn (Coach) và lịch dự giờ lại.",
        "Tổng hợp các lỗi sư phạm phổ biến nhất toàn trung tâm để tổ chức Workshop đào tạo nội bộ định kỳ hàng quý."
      ]
    }
  ],
  "rules": [
    "Điểm chất lượng giáo viên tổng hợp = 0.40 x Điểm Dự giờ + 0.30 x Điểm Khảo sát học viên (quy đổi) + 0.30 x Tỷ lệ học viên đạt chuẩn đầu ra & duy trì lớp.",
    "Quy tắc dự giờ công bằng: Phải dựa trên bằng chứng quan sát cụ thể (ví dụ: 'Giảng viên nói chiếm 80% thời gian buổi học, chỉ gọi 2/15 học viên phát biểu') thay vì nhận xét chung chung.",
    "Thời hạn phản hồi sau dự giờ <= 48 giờ để giáo viên kịp thời điều chỉnh ngay cho các buổi học tiếp theo."
  ],
  "pitfalls": [
    "Chỉ đánh giá giáo viên dựa trên cảm nhận 'vui tính' của học viên mà bỏ qua việc kiểm tra giáo viên có dạy đúng chuẩn đầu ra hay không.",
    "Dự giờ chỉ để 'bắt lỗi' và trừ lương mà không có hướng dẫn cách sửa, khiến giáo viên đối phó bằng cách diễn kịch trong buổi dự giờ báo trước.",
    "Không thu thập khảo sát học viên ẩn danh giữa khóa mà đợi đến cuối khóa mới khảo sát thì đã quá muộn để cứu vãn trải nghiệm lớp học."
  ],
  "checklist": [
    "Bảng tiêu chí Dự giờ sư phạm (Observation Rubric) chấm điểm định lượng 5 nhóm năng lực.",
    "Biểu mẫu Ghi chép dự giờ và Biên bản phản hồi 1-1 (Post-Observation Form).",
    "Bộ câu hỏi Khảo sát chất lượng lớp học giữa khóa và cuối khóa (ẩn danh, ngắn gọn 5 câu).",
    "Mẫu Kế hoạch cải thiện giảng dạy (PIP 30 ngày) và ma trận tính điểm KPI giáo viên."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
