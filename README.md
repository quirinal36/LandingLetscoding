This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app).

## Getting Started

First, run the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
# or
bun dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

You can start editing the page by modifying `app/page.tsx`. The page auto-updates as you edit the file.

This project uses [`next/font`](https://nextjs.org/docs/app/building-your-application/optimizing/fonts) to automatically optimize and load [Geist](https://vercel.com/font), a new font family for Vercel.

## Learn More

To learn more about Next.js, take a look at the following resources:

- [Next.js Documentation](https://nextjs.org/docs) - learn about Next.js features and API.
- [Learn Next.js](https://nextjs.org/learn) - an interactive Next.js tutorial.

You can check out [the Next.js GitHub repository](https://github.com/vercel/next.js) - your feedback and contributions are welcome!

## Deploy on Vercel

The easiest way to deploy your Next.js app is to use the [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme) from the creators of Next.js.

Check out our [Next.js deployment documentation](https://nextjs.org/docs/app/building-your-application/deploying) for more details.

## 블로그 데이터 연결

블로그는 Supabase의 `landing.blog_posts`에서 공개 글을 읽습니다. 목록·상세·RSS·사이트맵은 요청 시 DB를 조회하므로 글 변경에는 재빌드가 필요하지 않습니다. 블로그에서 카카오 로그인한 플랫폼 관리자와 지정 블로그 관리자만 작성·수정·삭제할 수 있습니다.

서버 환경변수는 `LETSCODING_LOUNGE_SUPABASE_URL`, `LETSCODING_LOUNGE_SUPABASE_PUBLISHABLE_KEY`입니다. Data API의 Exposed schemas에 `landing`이 등록되어 있어야 합니다. 조회에 secret 키는 사용하지 않습니다.

본문 `blocks`는 `{ type: "text", content }`, `{ type: "image", url, alt? }`, `{ type: "prompt", content }`를 지원합니다. 텍스트 안의 소제목·인용·코드 블록은 기존 문법을 유지합니다. 지원하지 않는 블록이나 DB 오류는 빈 글로 숨기지 않고 오류로 처리합니다.

대표 이미지 설명은 `cover_image_alt`에 저장하며 목록·상세·공유 미리보기의 대체 텍스트로 사용합니다. 본문 이미지는 각 블록의 `alt`를 사용합니다. 편집기의 이미지 설명에는 이미지가 전달하는 내용을 적고, 순수한 장식 이미지만 빈 값으로 둡니다. 설명은 사진 아래 캡션으로 표시하지 않습니다. 대표 이미지 설명 컬럼은 중앙 저장소의 `20261106031906_add_landing_blog_cover_image_alt.sql`로 관리합니다.

기존 8편은 `public.blog_posts`에서 복사했고 이미지도 기존 Supabase Storage URL을 사용합니다. 이후 `landing`의 글을 수정해도 `public` 원본과 자동 동기화되지 않습니다. `content/blog/*.md`와 `public/blog/`는 이전 자료로 보관하며 사이트의 데이터 원본이 아닙니다.

마이그레이션은 `../letscoding_lounge/supabase/migrations/`에서만 관리합니다. 데이터 복사는 `20260930012443_seed_landing_blog_posts.sql`에 기록되어 있습니다.

검증: `node scripts/check-blog.mjs`, `npm run build`.


### 관리자 로그인과 편집

- `/blog`에서 카카오 로그인하면 플랫폼 관리자와 지정 블로그 관리자에게 글 작성 버튼과 초안 목록이 보입니다. 공개 글 상세에는 수정·삭제 버튼이 보입니다.
- `/blog/editor`에서 작성하고 `/blog/editor?slug=글주소`에서 수정합니다. 텍스트·이미지 URL·코드 블록의 순서 변경, 대표 이미지, 카테고리(칼럼 `column`·정보 `info`·도구 `tools`), 공개/초안 저장을 지원합니다. 목록은 왼쪽 메뉴로 갈래를 오가며 칼럼은 `/blog`, 나머지는 `/blog/category/<갈래>`입니다. 도구 갈래는 `src/lib/tools.ts`의 수업 순서로 보여 줍니다. 이미지 파일 업로드는 아직 지원하지 않습니다.
- 삭제 전 확인하며, 저장 실패 시 폼 입력을 유지합니다. 수정 시각을 비교해 다른 곳에서 바뀐 글을 덮어쓰거나 삭제하지 않습니다.
- Supabase SSR PKCE와 호스트 전용 HttpOnly 쿠키를 사용합니다. `.letscoding.kr` 전체로 쿠키를 공유하지 않습니다. 서버 액션마다 사용자와 블로그 관리 권한을 확인하고, 사용자 JWT로 DB에 접근해 RLS도 적용합니다.
- 등록된 콜백은 `https://www.letscoding.kr/auth/callback`과 localhost/127.0.0.1의 3000·3100 포트입니다. 공용 Supabase의 기존 Kakao provider·site URL·다른 앱 콜백은 유지합니다.
- 인증 검증: 빌드 후 `npm run start -- --port 3100`을 실행하고 `node scripts/check-blog-auth.mjs`. 입력 검증: `node scripts/check-blog.mjs`.
- 브라우저에서 카카오 인증 화면 이동까지 확인했습니다. 실제 관리자 계정으로 로그인한 뒤 작성·수정·삭제하는 최종 확인과 사이트 배포는 별도입니다.

블로그 전용 관리자는 UUID `41f00437-af2e-4bc7-a720-b6a70f4db4f7` 계정입니다. `landing.can_manage_blog()`가 지정 계정 또는 기존 플랫폼 관리자에게만 권한을 허용하며, 지정 계정의 `public.profiles.role`은 `teacher`로 유지합니다. 이메일 변경으로 권한이 이동하지 않습니다.

## 온보딩 가이드 데이터 연결

온보딩 가이드(`/guide`)는 Supabase `landing` 스키마의 `guide_sessions`(세션)와 `guide_lessons`(편)를 요청 시 읽습니다. 편의 `chapters`는 `[{ title, start, blocks }]` 배열이며 `start`는 유튜브 챕터 시작 초(없으면 null), `blocks`는 블로그와 같은 `text`·`image`·`prompt` 블록입니다. 텍스트 블록은 블로그 문법에 `- 목록`과 `1. 번호 목록`을 더해 지원합니다. 준비 중인 편(`is_complete = false`)도 누구나 볼 수 있고 목차에 `준비 중`으로 표시됩니다. 본문이 없는 편은 `noindex`이며 사이트맵에서도 뺍니다.

- `/guide`는 표지와 전체 목차, `/guide/편주소`는 옆 목차·영상·교재 본문·이전/다음 편이 있는 읽기 화면입니다. 영상은 `youtube-nocookie.com` 임베드로 보여 주고 소제목을 누르면 그 시점부터 재생합니다.
- 관리자(블로그와 같은 `landing.can_manage_blog()` 권한)는 카카오 로그인 후 `/guide/editor`에서 편을, `/guide/editor/session`에서 세션을 작성·수정·삭제합니다. 유튜브 주소(watch·youtu.be·shorts)를 붙여 넣으면 ID만 저장합니다. 촬영 메모는 관리자만 읽는 `guide_lesson_notes`에 저장됩니다.
- 로그인·로그아웃 뒤 돌아갈 경로는 `landing-next` 쿠키(`/auth` 경로, 10분)로 전달하며 `/blog`·`/guide` 아래만 허용합니다.
- 마이그레이션은 `../letscoding_lounge/supabase/migrations/`의 `20261024145722_create_landing_guide.sql`(테이블·RLS)과 `20261024145740_seed_landing_guide.sql`(초기 목차 18편·촬영 메모), `20261029191351_update_landing_guide_feature_tour.sql`(기능 둘러보기 영상 반영, 새 편 2개 추가로 20편)입니다. 초안 문서는 `output/onboarding_guide/video-shooting-plan.md`이며 이후 수정은 DB가 기준입니다.

검증: `node scripts/check-guide.mjs`, `npm run build`.

## 프로젝트 문서와 이미지

- 해커톤 제안 슬라이드: `/hackathon`. 2박 3일·참가자 100명 기준의 12장 HTML 제안서이며 원본·검증 방법은 [output/hackathon-proposal/README.md](output/hackathon-proposal/README.md)를 참고합니다.
- 브로셔 웹 경로: `/brochure`. 10쪽을 세로로 이어 보고 `인쇄하기`로 가로 A4 한 쪽씩 출력합니다. `PDF 다운로드`는 `/brochure/pdf`입니다.
- 인쇄 원본은 `prototypes/brochure/brochure.html`, PDF는 `output/pdf/letscoding-lounge-brochure.pdf`입니다. 배포 시 원본으로 정적 경로를 생성하며 별도 앱 헤더는 포함하지 않습니다.
- 브로셔 검증: Playwright 경로를 `BROCHURE_PLAYWRIGHT`, Chrome 경로를 `BROCHURE_CHROME`, 실행 중인 페이지 주소를 `BROCHURE_URL`로 지정하고 `node prototypes/brochure/check.cjs`를 실행합니다.
- 학교용 세로 상세페이지: `prototypes/lounge-detail/index.html`이 편집 원본이며, 전달용 HTML·1200px 전체 이미지·분할 이미지는 `output/lounge-detail/`에서 관리합니다. 재출력 방법은 `prototypes/lounge-detail/README.md`를 참고합니다.
- AI EDU Expo 공교육 브로셔(공개 12쪽; 숨긴 4쪽은 원본에 보존): `/ai-edu-expo`. 편집 원본·이미지·검증 스크립트·수정 제안서는 `output/ai-edu-expo/`에서 관리합니다. 기존 `/brochure`와 별도 자료입니다.

- [랜딩 섹션 구성](docs/LANDING-PLAN.md) · [초기 요구사항](docs/PRD.md) · [디자인 시스템](docs/DESIGN.md)
- 장면 기획: [성장](docs/GROWTH-SCENE-PLAN.md), [진화](docs/EVOLVE-SCENE-PLAN.md), [히어로 모션](docs/HERO-MOTION-PLAN.md), [히어로 영상](docs/HERO-VIDEO-PLAN.md)
- 교육 모델: [라운지 확장 모델](docs/lounge_model.md), [경제 모델 근거](docs/ECONOMY-RESEARCH.md), [경제 모델 그림](docs/ECONOMY-FIGURE-PLAN.md)
- 영상 제작 자료는 [motion/README.md](motion/README.md), 시안·생성 원본은 `prototypes/`에 보관합니다.

사이트 로고 원본은 `src/assets/logo.png`, 교육 모델 도식은 `docs/assets/`에 있습니다. 서비스 이미지는 `public/`, Next.js 아이콘은 `src/app/`에서 관리합니다. 개인 메모는 Git에 포함하지 않는 `docs/private/`에 보관합니다.
