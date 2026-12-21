import { copyFile, mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

// Keep the editable deck usable from file:// and publish only the files it uses.
const source = "output/expo-talk";
const destination = "public/expo-talk";
const html = await readFile(path.join(source, "index.html"), "utf8");
const references = [...html.matchAll(/(?:src="|poster="|url\(")([^"]+)"/g)].map(match => match[1]);
let published = html;
for (const reference of new Set(references)) {
  if (reference.startsWith("../../public/")) {
    published = published.replaceAll(reference, reference.slice("../../public".length));
    continue;
  }
  const filename = reference.startsWith("../") ? path.basename(reference) : reference;
  const target = path.join(destination, filename);
  await mkdir(path.dirname(target), { recursive: true });
  await copyFile(path.join(source, reference), target);
  published = published.replaceAll(`"${reference}"`, `"/expo-talk/${filename}"`);
}
await writeFile(path.join(destination, "index.html"), published);

// 바이브코딩 쇼케이스(/why-vibe-coding). 글꼴은 public/fonts에 있는 것을 쓴다.
{
  const source = "output/why-vibe-coding";
  const destination = "public/why-vibe-coding";
  const html = await readFile(path.join(source, "index.html"), "utf8");
  await mkdir(path.join(destination, "assets"), { recursive: true });
  for (const file of new Set([...html.matchAll(/"(assets\/[^"]+)"/g)].map(match => match[1]))) {
    await copyFile(path.join(source, file), path.join(destination, file));
  }
  const fonts = await readFile(path.join(source, "fonts/fonts.css"), "utf8");
  await writeFile(path.join(destination, "fonts.css"), fonts.replaceAll("url(Pretendard", "url(/fonts/pretendard/Pretendard"));
  await writeFile(
    path.join(destination, "index.html"),
    html.replaceAll('"assets/', '"/why-vibe-coding/assets/').replace('"fonts/fonts.css"', '"/why-vibe-coding/fonts.css"'),
  );
}

// 마케팅 자동화 슬라이드(/marketing-automation). 글꼴은 쇼케이스가 만든 fonts.css를 같이 쓴다.
{
  const html = await readFile("output/marketing-automation/index.html", "utf8");
  await mkdir("public/marketing-automation", { recursive: true });
  await writeFile(
    "public/marketing-automation/index.html",
    html.replace('"../why-vibe-coding/fonts/fonts.css"', '"/why-vibe-coding/fonts.css"'),
  );
}
