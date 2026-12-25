# 블로그 발행 기록

## 2026-12-25

### Supabase와 데이터베이스 2편

정보 갈래의 "Supabase와 데이터베이스 총정리" 한 편을 같은 날 두 편으로 나눠 다시 발행했다. 1편은 기존 주소와 발행일을 유지했고 2편은 새 주소로 추가했다.

- [1편: 데이터베이스와 Supabase, 무료 범위, 연결 절차, CLI](https://www.letscoding.kr/blog/supabase-database-guide) · [원고](drafts/supabase-database-guide.md) · [표지·도표](drafts/supabase-database-guide.assets/)
- [2편: 유료 전환, 백업·보안, 팀원 권한, 다른 데이터베이스 비교](https://www.letscoding.kr/blog/supabase-operations-guide) · [원고](drafts/supabase-operations-guide.md) · [표지·도표](drafts/supabase-operations-guide.assets/)

요금과 조건은 2026년 12월 25일 공식 문서 기준이며 바뀌면 본문과 도표를 함께 고친다. Supabase의 `anon`·`service_role` 키 지원 종료가 2027년 초로 예정되어 있어 그때 1편 본문을 다시 확인한다.

비로그인 모바일과 데스크톱 화면, 두 글 사이 링크, 정보 목록, RSS, 사이트맵에서 두 편을 확인했다.

### 웹사이트 올리는 법 4편

정보 갈래로 네 편을 차례로 발행했다. 요금과 조건은 2026년 12월 25일에 각 회사의 공식 페이지에서 확인했고 출처는 각 글 끝에 있다. 요금이 바뀌면 본문과 도표를 함께 고친다.

- [배포 서비스 5곳 비교](https://www.letscoding.kr/blog/web-deploy-platforms-compared) · [원고](drafts/web-deploy-platforms-compared.md)
- [AWS·Google Cloud·Azure 비교](https://www.letscoding.kr/blog/aws-gcp-azure-compared) · [원고](drafts/aws-gcp-azure-compared.md)
- [국내 홈페이지·쇼핑몰 서비스 비교](https://www.letscoding.kr/blog/korean-website-platforms-compared) · [원고](drafts/korean-website-platforms-compared.md)
- [세 갈래 총정리](https://www.letscoding.kr/blog/how-to-choose-web-hosting) · [원고](drafts/how-to-choose-web-hosting.md)

표지와 도표는 각 `drafts/<slug>.assets/`의 HTML을 렌더한 것이다. 비로그인 모바일과 데스크톱 화면에서 제목, 이미지와 대체 텍스트, 글 사이 링크를 확인했고 정보 목록, RSS, 사이트맵에 네 편이 모두 나온다.

## 2026-10-21

학원장 대상 소개 글 세 편을 `landing.blog_posts`에 발행했다. 원고는 `drafts/`의 같은 slug 파일로 관리한다.

- https://www.letscoding.kr/blog/about-letscoding-company
- https://www.letscoding.kr/blog/letscoding-studio-launch
- https://www.letscoding.kr/blog/what-is-letscoding-lounge

Studio 글은 제공된 미리보기·레코 대화 스크린샷 두 장을 사용했다. 회사 글과 라운지 글 표지는 기존 사이트의 원장 프로필·라운지 프로필 화면을 재사용했다. 이미지 업로드 결과는 각 assets 디렉터리의 `uploaded.json`에 기록했다.

기존 `../letscoding_lounge/.claude/skills/blog-post/scripts/publish.py`를 모듈로 불러 사용했다. 원고 디렉터리는 이 저장소를 지정하고, `blog_posts` 요청만 `Accept-Profile`·`Content-Profile: landing`으로 처리했다. `public.blog_posts`는 변경하지 않았다. 이미지 블록에는 대체 텍스트를 포함했다.

검증: 원고 형식, 저장된 블록의 `decodePost()` 처리, 공개 이미지 HTTP 응답, 세 상세 페이지의 제목·이미지·색인 허용, 블로그 목록·사이트맵·RSS의 세 글 포함 여부를 확인했다.

구글 서치콘솔·네이버 서치어드바이저의 사이트맵 수동 재제출은 하지 않았다. 실제 검색 색인 여부는 별도로 확인해야 한다.

## 2026-10-21 (표지 교체)

`about-letscoding-company` 표지를 원장 수채화 일러스트로 바꿨다. 이미지는 `public/blog/about-letscoding-company/cover.jpg`(1253×705, 16:9)로 사이트에 함께 배포한다. 원고 assets의 `cover.jpg`도 같은 파일로 바꿨다. `uploaded.json`은 이전 업로드 기록이라 sha256이 달라졌고, 다시 발행하면 새로 업로드된다. DB의 `cover_image_url`은 블로그 편집 화면에서 `/blog/about-letscoding-company/cover.jpg`로 바꾼다.

## 2026-10-30 (프로필 사진 교체)

브랜드스토리와 `about-letscoding-company` 표지를 사용자가 제공한 흑백 프로필 사진(898×1280)으로 교체했다. 브랜드스토리는 `public/about/leehg-profile.jpg`를 사용하고, 블로그 표지는 Supabase Storage에 새 파일로 업로드한 뒤 `landing.blog_posts.cover_image_url`을 갱신했다. 목록 카드에서는 얼굴이 잘리지 않도록 이 글의 이미지 위치를 조정했다.

공개 글 13편의 대표·본문 이미지와 전체 글 목록(초안 없음)을 확인했다. 원장 프로필 사용처는 브랜드스토리와 위 글의 대표 이미지였다. 원고 assets와 `public/blog/about-letscoding-company/cover.jpg`도 첨부 원본으로 교체했고, `uploaded.json`에 새 해시와 URL을 기록했다. DB 본문과 다른 글은 변경하지 않았다.

### 여백 제거본으로 재교체

사용자가 추가 제공한 여백 제거 사진(868×1280)으로 같은 사용처를 다시 교체했다. 브랜드스토리는 이미지 캐시가 남지 않도록 `public/about/leehg-profile-cropped.jpg`를 사용한다. 블로그도 새 Storage URL로 갱신하고, 목록 카드의 이미지 위치를 10%로 조정했다. 원고 assets·배포용 표지·업로드 기록을 함께 갱신했으며, 업로드 파일이 첨부 원본과 일치하고 DB의 대표 이미지 외 필드가 유지되는지 검증했다.
