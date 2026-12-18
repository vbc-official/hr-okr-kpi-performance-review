#!/usr/bin/env python3
"""Python runner and input validator for hr-okr-kpi-performance-review."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "071",
  "slug": "hr-okr-kpi-performance-review",
  "title": "Triển khai đánh giá hiệu suất KPI/OKR nhân sự định kỳ",
  "description": "Thiết kế quy trình và bộ công cụ đánh giá hiệu suất nhân sự định kỳ theo KPI hoặc OKR (kết hợp đánh giá năng lực), gắn kết kết quả đánh giá với thưởng hiệu suất, tăng lương và làm căn cứ pháp lý hợp lệ theo BLLĐ.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Chu kỳ và đối tượng đánh giá",
      "detail": "Đánh giá theo tháng, quý hay năm; áp dụng cho khối Kinh doanh, Vận hành hay Hỗ trợ."
    },
    {
      "field": "Mục tiêu công ty / phòng ban",
      "detail": "Các chỉ tiêu chiến lược cấp công ty cần phân rã xuống từng vị trí."
    },
    {
      "field": "Tỷ trọng đánh giá",
      "detail": "Tỷ lệ kết hợp giữa Kết quả công việc (KPI/OKR, thường 70-80%) và Năng lực/Thái độ (20-30%)."
    },
    {
      "field": "Chính sách gắn kết kết quả",
      "detail": "Quy tắc xếp loại (A/B/C/D hoặc 1-5) tương ứng với hệ số thưởng, xét tăng lương hoặc kế hoạch cải thiện hiệu suất (PIP)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết lập mục tiêu đầu kỳ (Goal Setting)",
      "actions": [
        "Phân rã mục tiêu từ cấp Công ty -> Phòng ban -> Cá nhân; đảm bảo mỗi chỉ tiêu KPI đạt chuẩn SMART hoặc mỗi Objective có 3-5 Key Results đo lường được.",
        "Lập Phiếu giao chỉ tiêu có chữ ký/xác nhận của cả quản lý trực tiếp và nhân viên ngay từ đầu kỳ."
      ]
    },
    {
      "stepTitle": "Theo dõi giữa kỳ và phản hồi liên tục (Check-in)",
      "actions": [
        "Tổ chức rà soát tiến độ giữa kỳ (Mid-cycle Review) để điều chỉnh mục tiêu nếu bối cảnh kinh doanh thay đổi đột ngột.",
        "Lưu lại biên bản trao đổi khi nhân viên có dấu hiệu chậm tiến độ để làm bằng chứng hỗ trợ kịp thời."
      ]
    },
    {
      "stepTitle": "Thực hiện đánh giá cuối kỳ đa chiều",
      "actions": [
        "Bước 1: Nhân viên tự đánh giá (Self-review) kèm dẫn chứng số liệu hoàn thành.",
        "Bước 2: Quản lý trực tiếp đánh giá, đối chiếu số liệu thực tế và chấm điểm theo thang chuẩn.",
        "Bước 3: Hiệu chỉnh điểm (Calibration) giữa các phòng ban cùng cấp để đảm bảo công bằng, tránh tình trạng nơi chấm lỏng nơi chấm chặt."
      ]
    },
    {
      "stepTitle": "Tổ chức buổi trao đổi kết quả 1-on-1 và xử lý sau đánh giá",
      "actions": [
        "Quản lý trao đổi trực tiếp kết quả, ghi nhận điểm mạnh và điểm cần cải thiện với nhân viên.",
        "Chuyển kết quả xếp loại sang tính thưởng/nâng lương; đối với nhân sự xếp loại không đạt, kích hoạt Kế hoạch cải thiện hiệu suất (PIP - Performance Improvement Plan) trong 30-60 ngày."
      ]
    },
    {
      "stepTitle": "Hoàn thiện tính pháp lý của Quy chế đánh giá",
      "actions": [
        "Tham khảo ý kiến của tổ chức đại diện NLĐ tại cơ sở (nếu có) khi ban hành Quy chế đánh giá mức độ hoàn thành công việc.",
        "Lưu trữ đầy đủ phiếu giao mục tiêu, biên bản đánh giá và kết quả PIP để đảm bảo căn cứ pháp lý vững chắc."
      ]
    }
  ],
  "rules": [
    "Điểm hiệu suất tổng = (Điểm KPI/OKR x 70%-80%) + (Điểm Năng lực & Tuân thủ x 20%-30%).",
    "Quy tắc phân biệt: Không gắn trực tiếp 100% thưởng/phạt vào OKR tham vọng (stretch goals) vì sẽ khiến nhân viên đặt mục tiêu thấp an toàn; nên dùng KPI hoặc đánh giá tổng hợp để tính thưởng.",
    "Điều kiện pháp lý đơn phương chấm dứt do không hoàn thành công việc: Phải có Quy chế đánh giá đã tham khảo ý kiến đại diện NLĐ và chứng minh nhân viên 'thường xuyên không hoàn thành công việc' (ít nhất 2 lần đánh giá không đạt liên tiếp hoặc theo quy định cụ thể trong Quy chế)."
  ],
  "pitfalls": [
    "Đặt quá nhiều KPI (10-15 chỉ số/người) gây phân tán nguồn lực và khó theo dõi.",
    "Đánh giá dựa trên cảm tính cuối năm mà không có số liệu đầu kỳ hay phản hồi giữa kỳ.",
    "Dùng kết quả đánh giá không đạt để cho nghỉ việc ngay nhưng Quy chế đánh giá chưa từng được công bố hoặc thiếu chữ ký xác nhận giao chỉ tiêu đầu kỳ."
  ],
  "checklist": [
    "Quy chế đánh giá mức độ hoàn thành công việc chuẩn BLLĐ 2019.",
    "Mẫu Phiếu giao và đánh giá KPI/OKR (bao gồm phần Tự đánh giá, Quản lý đánh giá và Xếp loại).",
    "Hướng dẫn tổ chức buổi họp Hiệu chỉnh điểm (Calibration) và trao đổi 1-on-1.",
    "Mẫu Kế hoạch cải thiện hiệu suất (PIP) cho nhân sự chưa đạt yêu cầu."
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
