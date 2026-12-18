#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="366"
SKILL_SLUG="hpe-teacher-qa-class-observation"
REPO_URL="https://github.com/vbc-official/hpe-teacher-qa-class-observation.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Đề cương & Giáo án chuẩn" "Khung chương trình, chuẩn đầu ra từng buổi và tài liệu giảng dạy chuẩn của tổ chức."
  printf '  - %s: %s\n' "Lịch dạy & Danh sách giáo viên" "Lịch phân công giảng dạy, thâm niên giáo viên (mới tuyển vs kỳ cựu) và phản hồi học viên hiện có."
  printf '  - %s: %s\n' "Dữ liệu học tập của lớp" "Tỷ lệ chuyên cần, tỷ lệ nộp bài tập và điểm kiểm tra giữa kỳ/cuối kỳ của các lớp giáo viên đang phụ trách."
  printf '  - %s: %s\n' "Chính sách nhân sự học thuật" "Quy định thưởng phạt, lộ trình đào tạo nội bộ (PD - Professional Development) và tái ký hợp đồng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tiêu chí Dự giờ sư phạm (Observation Rubric) chấm điểm định lượng 5 nhóm năng lực."
  printf '%s\n' "2. [ ] Biểu mẫu Ghi chép dự giờ và Biên bản phản hồi 1-1 (Post-Observation Form)."
  printf '%s\n' "3. [ ] Bộ câu hỏi Khảo sát chất lượng lớp học giữa khóa và cuối khóa (ẩn danh, ngắn gọn 5 câu)."
  printf '%s\n' "4. [ ] Mẫu Kế hoạch cải thiện giảng dạy (PIP 30 ngày) và ma trận tính điểm KPI giáo viên."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
