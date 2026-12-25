---
slug: supabase-database-guide
title: Supabase란? 바이브코딩으로 로그인·게시판·예약 만들기, 무료 범위부터 CLI까지 (1편)
summary: 데이터베이스는 왜 필요하고 Supabase 무료 요금제로 어디까지 할 수 있을까요? AI로 연결하는 절차와 비밀 키 관리, Supabase CLI를 쓰면 좋은 점까지 공식 문서로 정리했습니다.
category: info
author_name: 이형구
author_title: 렛츠코딩앤플레이학원 원장
cover: cover.png
cover_image_alt: 웹사이트 화면에서 나온 로그인, 게시글, 예약 정보가 원통 모양의 데이터베이스에 차곡차곡 쌓이는 그림. 제목은 내 사이트의 기억, 데이터베이스.
blocks: text, fig1.png, text
fig1.png_alt: 기능별로 저장하는 정보와 Supabase 기능을 정리한 표. 로그인은 이메일과 가입일을 Auth에, 자료 업로드는 파일을 Storage에 두고 파일 이름과 올린 사람을 Database에, 게시판은 글과 댓글과 작성자를 Database에, 예약은 날짜와 시간과 예약자와 상태를 Database에 저장합니다.
---

# 본문 1

AI에게 부탁해 게시판을 만들었습니다. 글을 쓰면 화면에 잘 나옵니다. 그런데 새로고침하니 글이 사라지거나, 다른 사람 휴대폰에서는 보이지 않습니다. 글을 함께 보관할 곳이 없기 때문입니다.

그 보관 장소가 데이터베이스입니다. 이 글은 두 편 중 1편입니다. 데이터베이스가 하는 일을 살펴보고, 바이브코딩에서 많이 쓰이는 Supabase의 무료 범위와 연결 방법, CLI까지 정리합니다.

유료 전환과 백업, 보안, 팀원 권한, 다른 서비스와의 비교는 2편에 있습니다.
https://www.letscoding.kr/blog/supabase-operations-guide

조건은 2026년 12월 25일에 Supabase 공식 문서에서 확인했습니다.

## 데이터베이스는 무엇이고 왜 쓰나요

데이터베이스는 정보를 정해진 모양으로 저장하고, 필요할 때 찾아 주는 프로그램입니다. 엑셀 표를 떠올리면 쉽습니다. 회원 표, 게시글 표, 예약 표가 있고 표마다 한 줄씩 정보가 쌓입니다.

엑셀 파일과 다른 점은 여러 사람이 동시에 써도 된다는 것입니다. 손님 두 명이 같은 시간을 누를 때 한 명만 예약되도록 규칙을 걸 수 있습니다. 회원은 자기 예약만 보고, 관리자는 전부 보게 나눌 수도 있습니다.

반대로 가게 소개나 포트폴리오처럼 내용을 보여 주기만 하는 사이트라면 데이터베이스가 없어도 됩니다. 방문자가 남긴 것을 기억해야 할 때 필요합니다.

# 본문 2

## Supabase는 무엇을 해 주나요

로그인과 게시판을 만들려면 원래 데이터베이스, 회원 관리, 파일 저장소를 따로 준비해야 합니다. Supabase는 이 셋을 한곳에 묶어 제공합니다.

중심에는 PostgreSQL이라는 데이터베이스가 있습니다. 여러 회사가 함께 쓰는 공개된 종류라서 나중에 다른 곳으로 옮길 길이 있습니다. 여기에 로그인을 맡는 Auth, 사진과 문서를 담는 Storage가 붙습니다. 서버 위치로 서울을 고를 수도 있습니다.

Supabase가 화면까지 올려 주는 것은 아닙니다. 화면은 Vercel 같은 배포 서비스에 두고 Supabase와 연결하는 구성이 흔합니다. 배포 서비스 고르는 법은 앞선 글에 정리했습니다.
https://www.letscoding.kr/blog/web-deploy-platforms-compared

## 무료 계정으로 할 수 있는 범위

무료 요금제(Free)에서도 데이터베이스, 로그인, 파일 저장, 실시간 기능을 모두 쓸 수 있습니다. 사용 중인 프로젝트는 두 개까지입니다. 프로젝트마다 데이터베이스는 500MB를 쓸 수 있고, 파일은 1GB, 로그인하는 이용자는 한 달 5만 명까지입니다. 연습하거나 작은 모임에서 시험해 보기에는 넉넉합니다.

숫자보다 먼저 볼 조건은 정지입니다. 일주일 동안 데이터베이스를 쓴 흔적이 적으면 프로젝트가 멈출 수 있습니다. 미리 메일로 알려 주고 1년 안에는 다시 켤 수 있지만, 손님이 그 사이에 들어오면 로그인도 예약도 되지 않습니다.

용량을 넘기면 바로 요금이 청구되지는 않습니다. 먼저 알림이 오고, 계속 넘기면 서비스가 제한됩니다.

상업적으로 써도 되는지도 자주 묻는 부분입니다. 확인한 범위에서는 Supabase 약관과 이용 정책에 무료 요금제의 상업적 이용을 막는 조항이 없었습니다. 다만 허용된다는 것과 운영에 알맞다는 것은 다릅니다. 무료에는 자동 백업이 없어서, 손님 정보를 받기 시작하면 유료 전환을 따져 봐야 합니다.

## 바이브코딩으로 Supabase를 연결하는 절차

먼저 Supabase에 가입하고 새 프로젝트를 만듭니다. 이때 지역은 서울(Northeast Asia)을 고르고, 데이터베이스 비밀번호는 비밀번호 관리 앱에 적어 둡니다.

다음은 주소와 열쇠를 프로젝트에 넣을 차례입니다. Supabase 화면의 Connect를 누르면 프로젝트 주소와 공개용 키(Publishable key)가 나옵니다. Next.js라면 .env.local 파일에 아래 두 줄로 적습니다.

NEXT_PUBLIC_SUPABASE_URL=프로젝트 주소
NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=공개용 키

그다음 AI에게 만들 기능과 규칙을 함께 말합니다. 이때 행 수준 보안(RLS)을 꼭 넣습니다. "본인이 쓴 예약만 볼 수 있다" 같은 규칙을 표마다 거는 기능입니다. 이렇게 시작할 수 있습니다.

> Supabase로 예약 기능을 만들어 줘. 로그인한 사람만 예약하고, 자기 예약만 보고 취소할 수 있어야 해. 같은 시간에는 한 명만 예약되게 하고, 모든 표에 RLS를 켜고 규칙을 설명해 줘.

만들어졌다면 계정 두 개로 확인합니다. 첫 번째 계정으로 예약한 뒤 두 번째 계정에서 그 예약이 보이지 않아야 합니다. 로그아웃한 상태에서도 열어 보세요. Supabase의 Security Advisor는 RLS가 빠진 표 같은 위험을 찾아 줍니다.

마지막으로 배포 서비스의 환경 변수에도 같은 값을 넣고 공개합니다. 내 컴퓨터의 .env.local 파일은 GitHub에 올리지 않습니다.

## 비밀 키는 화면 코드에 넣지 마세요

키는 두 종류입니다. sb_publishable로 시작하는 공개용 키는 방문자에게 보여도 되는 키입니다. RLS가 허락한 자료까지만 닿기 때문입니다.

sb_secret으로 시작하는 비밀 키는 RLS를 건너뛰고 모든 자료를 다룹니다. 서버에서만 쓰고, 화면 코드나 채팅창, 캡처 사진에 남기지 않아야 합니다.

예전 설명에 나오는 anon과 service_role은 2027년 초에 지원을 끝낼 예정입니다. AI가 eyJ로 시작하는 긴 키를 달라고 하면 예전 방식이니, 새 키로 만들어 달라고 하세요.

## AI가 Supabase를 직접 다루게 하려면

MCP라는 연결을 쓰면 Claude Code나 Codex, Cursor 같은 도구가 Supabase의 표를 직접 살펴보고 고칠 수 있습니다. 브라우저에서 로그인해 허락하는 방식입니다. 도구별 연결 명령은 공식 안내에 있습니다.
https://supabase.com/docs/guides/ai-tools/mcp

편한 만큼 조심해야 합니다. Supabase는 운영 중인 데이터는 꼭 필요할 때만 연결하고, 특정 프로젝트로 범위를 좁히고, 읽기 전용으로 두라고 권합니다. 게시글 속에 숨은 문장을 AI가 명령으로 착각할 수 있어서입니다. AI가 실행하려는 작업은 하나씩 보고 승인하는 편이 안전합니다.

## Supabase CLI는 무엇인가요

CLI는 마우스로 누르는 대신 터미널에 글자로 명령하는 도구입니다. Supabase CLI를 설치하면 표 만들기, 변경 사항 올리기, 백업 내려받기를 명령어로 할 수 있습니다.

명령어를 외울 필요는 없습니다. Claude Code나 Codex처럼 터미널을 쓰는 AI가 대신 실행합니다. 웹 화면의 버튼은 사람이 눌러야 하지만, 글자 명령은 AI가 바로 다룰 수 있습니다. 바이브코딩과 잘 맞는 이유입니다.

## 바이브코딩에 CLI를 쓰면 좋은 점

가장 큰 장점은 변경 기록입니다. 표를 바꿀 때마다 마이그레이션이라는 파일이 남습니다. 언제 어떤 칸을 추가했는지 코드와 함께 GitHub에 보관되니, 다음 날 새 대화를 열어도 AI가 파일을 읽고 이어서 작업합니다.

연습용 데이터베이스를 내 컴퓨터에 띄울 수도 있습니다. AI가 표를 통째로 지워도 실제 손님 자료는 그대로입니다. 이 기능에는 Docker 같은 프로그램이 필요하고, 무료이며 프로젝트 사용량도 줄지 않습니다.

데이터베이스의 구조를 코드용 설명서(타입)로 뽑아 줄 수도 있습니다. AI가 없는 칸 이름을 지어내는 실수를 일찍 찾게 됩니다. 무료 요금제에서 직접 백업할 때 쓰는 도구도 CLI입니다.

## CLI를 처음 쓰는 순서

Node.js 20 이상이 설치되어 있다면 프로젝트 폴더에서 이렇게 시작합니다.

npm install supabase --save-dev
npx supabase init
npx supabase login
npx supabase link

설치하고, 설정 폴더를 만들고, 로그인한 뒤, 인터넷에 있는 내 프로젝트와 연결하는 순서입니다. 이후에는 AI에게 이렇게 부탁합니다.

> 표를 바꿀 때는 Supabase CLI로 마이그레이션 파일을 만들어 줘. 내 컴퓨터에서 먼저 시험하고, 실제 데이터베이스에 올리기 전에 바뀌는 내용을 설명하고 내 허락을 받아 줘.

이 방식을 시작했다면 웹 화면에서 실제 표를 직접 고치지 않는 것이 좋습니다. 기록에 없는 변경이 생기면 다음에 올릴 때 오류가 날 수 있습니다.

## 만들기 전에 표부터 그려 보세요

로그인, 게시판, 예약은 모두 정보를 저장하고 보여 줄 사람을 정하는 일입니다. 무엇을 저장하고 누가 볼 수 있어야 하는지 종이에 표로 그려 보세요. 그 그림을 AI에게 설명하면 첫 결과부터 원하는 모습에 가까워집니다.

연습을 마치고 실제 손님을 받을 때가 되면 백업과 권한을 챙겨야 합니다. 2편에서 이어집니다.
https://www.letscoding.kr/blog/supabase-operations-guide

## 출처

Supabase 요금, 프로젝트 정지, 약관
https://supabase.com/pricing
https://supabase.com/docs/guides/platform/billing-faq
https://supabase.com/docs/guides/platform/free-project-pausing
https://supabase.com/terms

Supabase 연결, 키, 보안, 지역
https://supabase.com/docs/guides/getting-started/quickstarts/nextjs
https://supabase.com/docs/guides/api/api-keys
https://supabase.com/docs/guides/database/postgres/row-level-security
https://supabase.com/docs/guides/platform/regions

Supabase CLI와 마이그레이션
https://supabase.com/docs/guides/local-development/cli/getting-started
https://supabase.com/docs/guides/deployment/database-migrations

렛츠코딩앤플레이학원
전북특별자치도 완주군 이서면 출판로 46-5, 301호
063-714-2536
