<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-teacher-qa-class-observation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-teacher-qa-class-observation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '366'
$SkillSlug = 'hpe-teacher-qa-class-observation'
$RepoUrl = 'https://github.com/vbc-official/hpe-teacher-qa-class-observation.git'

$RequiredInputs = @(
    @{ Field = 'Đề cương & Giáo án chuẩn'; Detail = 'Khung chương trình, chuẩn đầu ra từng buổi và tài liệu giảng dạy chuẩn của tổ chức.' },
    @{ Field = 'Lịch dạy & Danh sách giáo viên'; Detail = 'Lịch phân công giảng dạy, thâm niên giáo viên (mới tuyển vs kỳ cựu) và phản hồi học viên hiện có.' },
    @{ Field = 'Dữ liệu học tập của lớp'; Detail = 'Tỷ lệ chuyên cần, tỷ lệ nộp bài tập và điểm kiểm tra giữa kỳ/cuối kỳ của các lớp giáo viên đang phụ trách.' },
    @{ Field = 'Chính sách nhân sự học thuật'; Detail = 'Quy định thưởng phạt, lộ trình đào tạo nội bộ (PD - Professional Development) và tái ký hợp đồng.' }
)
$Checklist = @(
    'Bảng tiêu chí Dự giờ sư phạm (Observation Rubric) chấm điểm định lượng 5 nhóm năng lực.',
    'Biểu mẫu Ghi chép dự giờ và Biên bản phản hồi 1-1 (Post-Observation Form).',
    'Bộ câu hỏi Khảo sát chất lượng lớp học giữa khóa và cuối khóa (ẩn danh, ngắn gọn 5 câu).',
    'Mẫu Kế hoạch cải thiện giảng dạy (PIP 30 ngày) và ma trận tính điểm KPI giáo viên.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm soát chất lượng giảng dạy, dự giờ và đánh giá giáo viên'
            Category = 'Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
