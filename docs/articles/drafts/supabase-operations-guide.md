---
slug: supabase-operations-guide
title: Supabase 유료 전환은 언제? 백업·보안·팀원 권한과 다른 데이터베이스 비교 (2편)
summary: 실제 손님 정보를 받기 시작하면 무엇을 챙겨야 할까요? Supabase Pro의 백업과 보안, 조직과 Developer·Administrator 권한, 상업용으로 쓸 수 있는 데이터베이스 여섯 곳을 비교했습니다.
category: info
author_name: 이형구
author_title: 렛츠코딩앤플레이학원 원장
cover: cover.png
cover_image_alt: 원통 모양의 데이터베이스에서 똑같은 사본이 하나 더 만들어지고, 그 앞을 자물쇠가 지키는 그림. 제목은 손님을 받기 전, 백업과 권한.
blocks: text, fig1.png, text, fig2.png, text, fig3.png, text
fig1.png_alt: Supabase Free와 Pro 비교표. 월 요금은 0달러와 25달러부터, 데이터베이스는 500MB와 8GB, 파일은 1GB와 100GB, 월 이용자는 5만 명과 10만 명, 자동 백업은 없음과 매일 7일 보관, 미사용 시 정지는 1주와 정지 없음, 기록 보관은 1일과 7일입니다.
fig2.png_alt: Supabase 조직 역할 비교표. Owner는 모든 권한을 갖고, Administrator는 결제와 프로젝트 설정을 바꾸고 팀원을 초대할 수 있지만 조직 설정 변경과 프로젝트 이전과 Owner 추가는 할 수 없습니다. Developer는 데이터를 보고 고칠 수 있지만 프로젝트 설정과 결제를 바꾸거나 팀원을 초대할 수 없습니다. Read-Only는 보기만 가능하며 Team 요금제부터 제공됩니다.
fig3.png_alt: 데이터베이스 서비스 여섯 곳 비교표. Supabase, Firebase Firestore, Neon, Cloudflare D1, MongoDB Atlas, PlanetScale의 종류, 무료 범위, 유료 시작 가격, 백업을 비교합니다. PlanetScale만 무료 요금제가 없고 월 5달러부터 시작합니다.
---

# 본문 1

Supabase로 로그인과 예약 기능을 만들었습니다. 이제 실제 손님이 이름과 연락처를 남기기 시작합니다. 이때부터는 기능보다 먼저 물어볼 것이 있습니다. 자료가 지워지면 되돌릴 수 있는지, 누가 그 정보를 볼 수 있는지입니다.

이 글은 두 편 중 2편입니다. 유료 전환이 필요한 이유를 백업과 보안 중심으로 살펴보고, 팀원에게 권한을 주는 방법과 상업용으로 쓸 수 있는 다른 데이터베이스까지 정리합니다.

데이터베이스가 무엇인지, AI로 Supabase를 어떻게 연결하는지는 1편에 있습니다.
https://www.letscoding.kr/blog/supabase-database-guide

가격과 조건은 2026년 12월 25일에 각 회사의 공식 문서에서 확인했습니다. 모두 세금을 뺀 미국 달러 기준입니다.

## 무료와 유료는 무엇이 다른가요

Supabase는 무료인 Free로 시작해 월 25달러부터인 Pro로 올리는 구조입니다. 용량도 늘어나지만, 운영하는 사람에게 더 중요한 차이는 백업과 정지 여부입니다.

# 본문 2

## 유료로 바꿔야 하는 이유, 백업

가장 큰 이유는 백업입니다. 무료 요금제에는 자동 백업이 없습니다. AI가 표를 잘못 지웠을 때 되돌릴 사본이 없다는 뜻입니다. Supabase도 무료 이용자에게 데이터를 정기적으로 직접 내려받아 다른 곳에 보관하라고 권합니다. 이때 1편에서 소개한 Supabase CLI를 씁니다.

월 25달러부터인 Pro에서는 매일 백업하고 7일 동안 보관합니다. 어제 상태로는 돌아갈 수 있지만 오늘 들어온 예약은 잃을 수 있습니다. 원하는 시각으로 되돌리는 기능(PITR)은 월 100달러 정도를 더 냅니다.

유료로 바꿔도 남는 빈틈이 두 가지 있습니다. 데이터베이스 백업에는 파일 저장소(Storage)에 올린 사진과 문서가 들어가지 않습니다. 프로젝트를 삭제하면 백업까지 함께 지워집니다. 중요한 파일은 따로 복사해 두어야 합니다.

## 유료로 바꿔야 하는 이유, 보안

Pro에서는 이미 유출된 비밀번호로 가입하는 것을 막고, 일정 시간이 지나면 자동으로 로그아웃시킬 수 있습니다. 관리하는 사람 모두에게 2단계 인증을 강제하는 설정도 유료부터입니다. 문제가 생겼을 때 살펴볼 기록은 1일에서 7일로 늘어납니다.

그런데 가장 중요한 보안 설정은 무료에도 있습니다. 행 수준 보안(RLS)입니다. "본인이 쓴 예약만 볼 수 있다" 같은 규칙을 표마다 거는 기능입니다. 이 설정과 접근 권한이 잘못되어 있으면 Pro를 써도 남의 정보가 보일 수 있습니다. 요금제를 올리는 것이 보안 점검을 대신해 주지는 않습니다.

정리하면 손님의 이름과 연락처, 예약이나 주문이 쌓이기 시작할 때가 유료로 바꿀 때입니다. 잃어버렸을 때 다시 만들 수 없는 자료인지 생각해 보면 판단이 쉽습니다.

## Pro 요금은 정확히 얼마인가요

기본 25달러에 가장 작은 서버(Micro) 한 대 값이 포함됩니다. 프로젝트를 하나 더 만들면 월 10달러쯤 추가됩니다. 요금은 프로젝트가 아니라 조직 단위로 매겨서, 무료와 유료 프로젝트를 한 조직에 섞을 수 없습니다.

Pro에는 지출 한도(Spend Cap)가 처음부터 켜져 있어 데이터 전송량 같은 항목이 초과 청구되지 않습니다. 대신 제공량을 계속 넘기면 이용이 제한될 수 있습니다. 서버 추가나 PITR처럼 직접 고른 항목은 이 한도와 상관없이 청구됩니다.

## 조직은 왜 만들고, 팀원은 어떻게 추가하나요

Supabase는 조직 안에 프로젝트가 들어가는 구조입니다. 가입하면 기본 조직이 하나 생기고, 필요하면 더 만들 수 있습니다. 결제와 팀원이 조직 단위로 묶이므로 회사 일과 개인 연습, 서로 다른 고객의 일은 조직을 나누는 편이 깔끔합니다.

팀원을 추가하려면 조직의 Team 화면에서 상대방 이메일과 역할을 골라 초대합니다. 초대는 24시간 동안 유효합니다. 유료에서만 되는 기능은 아닙니다. 무료에서도 팀원 수에 제한이 없고 Owner, Administrator, Developer 역할을 쓸 수 있습니다.

# 본문 3

계정 하나를 여럿이 나눠 쓰지 말고 각자 초대하는 데는 이유가 있습니다. 그만둔 사람만 빼면 되고, 비밀번호를 돌려 쓸 일이 없습니다. 2단계 인증도 각자 걸 수 있습니다. 대표가 휴대폰을 잃어버려도 다른 Owner가 있으면 조직에 들어갈 수 있습니다.

## Developer와 Administrator 중 무엇을 줄까요

표를 만들고 기능을 개발할 사람은 Developer로 충분합니다. 결제와 프로젝트 설정, 팀원 초대까지 맡길 사람에게만 Administrator를 줍니다. 외부 업체에 작업을 맡길 때도 업체 이메일을 초대하고, Owner는 우리 쪽에 남겨 두세요.

Developer라고 안전한 역할은 아닙니다. 고객 정보를 보고 지울 수 있고 모든 자료에 닿는 비밀 키도 볼 수 있습니다. 보기만 가능한 Read-Only와 특정 프로젝트만 여는 권한은 월 599달러부터인 Team 요금제에서 제공됩니다. 그보다 작은 팀이라면 연습용과 운영용을 다른 조직에 두고, 운영 조직에는 꼭 필요한 사람만 초대하는 방법이 있습니다.

## 사이트를 열기 전에 확인할 것

회원 가입 메일은 꼭 시험해 보세요. Supabase가 기본으로 주는 메일은 시험용이라 한 시간에 두 통까지만, 그것도 팀원 주소로만 보냅니다. 유료로 바꿔도 같습니다. 손님을 받으려면 외부 메일 발송 서비스(SMTP)를 연결해야 하고, 이 연결은 무료 요금제에서도 됩니다.

백업은 있는지가 아니라 되살아나는지가 중요합니다. 연습용 프로젝트에서 한 번 복구해 보면 실제 상황에서 덜 당황합니다.

## 상업용으로 쓸 수 있는 다른 데이터베이스

Supabase만 있는 것은 아닙니다. 아래는 사업용 사이트에도 쓰이는 관리형 서비스들입니다. 대부분 무료로 시작해 유료로 키우고, PlanetScale은 처음부터 유료입니다.

# 본문 4

Firebase의 Firestore는 구글이 운영합니다. 로그인과 알림까지 함께 쓸 수 있어 휴대폰 앱에 자주 쓰이고 서울 지역도 있습니다. 표가 아닌 문서 형태로 저장하므로 Supabase와 설계 방식이 다릅니다. 유료는 쓴 만큼 내는 방식이라 예산 알림부터 걸어 두세요.

Neon은 Supabase와 같은 PostgreSQL입니다. 쓰지 않으면 잠들고 요청이 오면 깨어나며, 유료에도 최소 요금이 없습니다. 공식 지역 목록에 서울은 없고 가까운 곳은 싱가포르입니다.

Cloudflare D1은 Cloudflare Workers로 사이트를 만들 때 잘 맞습니다. 무료에서도 최근 7일 안의 원하는 시각으로 되돌릴 수 있습니다. 로그인과 파일 저장은 따로 마련해야 합니다.

MongoDB Atlas는 항목이 자주 바뀌는 자료를 문서 형태로 담기 좋습니다. 무료는 학습용, 운영용은 월 56.94달러부터인 전용 서버라고 안내합니다.

PlanetScale은 데이터베이스에 집중한 서비스로 PostgreSQL과 MySQL을 고를 수 있습니다. 무료 요금제가 없고, 가장 작은 PostgreSQL이 월 5달러입니다. 월 5달러 상품은 서버가 한 대라서 개발용이나 방문이 적은 서비스에 맞습니다.

## 그래서 무엇을 고르면 될까요

아래는 위 내용을 바탕으로 한 제안입니다.

로그인, 게시판, 자료 업로드, 예약이 모두 필요한 첫 서비스라면 Supabase가 무난합니다. 한곳에서 관리되고 AI 도구와 연결하는 공식 안내도 잘 갖춰져 있습니다. 휴대폰 앱과 알림이 중심이면 Firebase를, 이미 Cloudflare로 만들고 있다면 D1을 먼저 보세요.

로그인은 다른 서비스로 해결했고 PostgreSQL만 필요하다면 Neon이나 PlanetScale도 좋은 후보입니다. 예약금이나 상품 결제가 중심이라면 직접 만들기 전에 국내 쇼핑몰 서비스도 비교해 보세요.
https://www.letscoding.kr/blog/how-to-choose-web-hosting

## 무료로 시작해서 언제 바꾸면 되나요

혼자 연습하는 동안은 무료로 충분합니다. 실제 손님 정보가 처음 들어오는 날을 전환일로 잡아 보세요. 그날까지 자동 백업, 모든 표의 RLS, 관리자 2단계 인증, 메일 발송, 두 번째 Owner를 확인하면 됩니다. 개인정보를 받는다면 개인정보 처리방침도 함께 준비해야 합니다.

데이터베이스는 화면에 보이지 않아 잊기 쉽습니다. 화면은 다시 만들 수 있어도 손님이 남긴 기록은 다시 만들 수 없습니다. 오늘 자료가 모두 사라진다면 어디서 되찾을 수 있는지, 그 답부터 준비해 두세요.

## 출처

Supabase 요금, 결제 방식, 지출 한도
https://supabase.com/pricing
https://supabase.com/docs/guides/platform/billing-on-supabase
https://supabase.com/docs/guides/platform/billing-faq
https://supabase.com/docs/guides/platform/cost-control

Supabase 백업, 보안, 팀원 역할, 메일
https://supabase.com/docs/guides/platform/backups
https://supabase.com/docs/guides/security/production-checklist
https://supabase.com/docs/guides/database/postgres/row-level-security
https://supabase.com/docs/guides/platform/mfa/org-mfa-enforcement
https://supabase.com/docs/guides/platform/access-control
https://supabase.com/docs/guides/auth/auth-smtp

Firebase 요금과 백업
https://firebase.google.com/pricing
https://firebase.google.com/docs/firestore/pricing
https://firebase.google.com/docs/firestore/backups

Neon 요금과 지역
https://neon.com/docs/introduction/plans
https://neon.com/docs/introduction/regions

Cloudflare D1 요금과 되돌리기
https://developers.cloudflare.com/d1/platform/pricing/
https://developers.cloudflare.com/d1/reference/time-travel/

MongoDB Atlas 요금과 제한
https://www.mongodb.com/pricing
https://www.mongodb.com/docs/atlas/reference/free-shared-limitations/
https://www.mongodb.com/docs/atlas/reference/flex-limitations/

PlanetScale 요금과 백업
https://planetscale.com/pricing
https://planetscale.com/docs/postgres/backups

렛츠코딩앤플레이학원
전북특별자치도 완주군 이서면 출판로 46-5, 301호
063-714-2536
