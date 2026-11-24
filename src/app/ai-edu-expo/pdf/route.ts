import { readFile } from "node:fs/promises";
import path from "node:path";

export const dynamic = "force-static";

export async function GET() {
  const file = await readFile(path.join(process.cwd(), "output/pdf/letscoding-school-brochure.pdf"));
  return new Response(file, {
    headers: {
      "Content-Type": "application/pdf",
      // 링크나 QR로 열어도 브라우저 보기 대신 바로 내려받게 한다.
      "Content-Disposition": 'attachment; filename="letscoding-school-brochure.pdf"',
    },
  });
}
