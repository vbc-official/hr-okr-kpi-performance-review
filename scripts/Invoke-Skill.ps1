<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-okr-kpi-performance-review.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-okr-kpi-performance-review'
)

$ErrorActionPreference = 'Stop'
$SkillId = '071'
$SkillSlug = 'hr-okr-kpi-performance-review'
$RepoUrl = 'https://github.com/vbc-official/hr-okr-kpi-performance-review.git'

$RequiredInputs = @(
    @{ Field = 'Chu kỳ và đối tượng đánh giá'; Detail = 'Đánh giá theo tháng, quý hay năm; áp dụng cho khối Kinh doanh, Vận hành hay Hỗ trợ.' },
    @{ Field = 'Mục tiêu công ty / phòng ban'; Detail = 'Các chỉ tiêu chiến lược cấp công ty cần phân rã xuống từng vị trí.' },
    @{ Field = 'Tỷ trọng đánh giá'; Detail = 'Tỷ lệ kết hợp giữa Kết quả công việc (KPI/OKR, thường 70-80%) và Năng lực/Thái độ (20-30%).' },
    @{ Field = 'Chính sách gắn kết kết quả'; Detail = 'Quy tắc xếp loại (A/B/C/D hoặc 1-5) tương ứng với hệ số thưởng, xét tăng lương hoặc kế hoạch cải thiện hiệu suất (PIP).' }
)
$Checklist = @(
    'Quy chế đánh giá mức độ hoàn thành công việc chuẩn BLLĐ 2019.',
    'Mẫu Phiếu giao và đánh giá KPI/OKR (bao gồm phần Tự đánh giá, Quản lý đánh giá và Xếp loại).',
    'Hướng dẫn tổ chức buổi họp Hiệu chỉnh điểm (Calibration) và trao đổi 1-on-1.',
    'Mẫu Kế hoạch cải thiện hiệu suất (PIP) cho nhân sự chưa đạt yêu cầu.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Triển khai đánh giá hiệu suất KPI/OKR nhân sự định kỳ'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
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
