import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
