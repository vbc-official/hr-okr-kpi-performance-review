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
