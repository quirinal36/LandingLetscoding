---
slug: web-deploy-platforms-compared
category: info
title: Vercel · Netlify · Cloudflare · Railway · Render 비교, 내가 만든 웹사이트는 어디에 올릴까
summary: AI로 만든 웹사이트를 인터넷에 공개하려면 어디에 올려야 할까요? 배포 서비스 다섯 곳의 공통점과 차이점, 무료 요금제의 조건을 2026년 12월 25일 공식 문서로 정리했습니다.
author_name: 이형구
author_title: 렛츠코딩앤플레이학원 원장
cover: cover.png
cover_image_alt: 내 컴퓨터의 폴더에서 출발한 선이 다섯 갈래로 나뉘어 인터넷으로 이어지는 그림. 제목은 만든 사이트, 어디에 올릴까.
blocks: text, fig1.png, text, fig2.png, text
fig1.png_alt: 배포 서비스 다섯 곳 비교표. Vercel은 화면 중심 사이트와 Next.js, Netlify는 정적 사이트와 폼, Cloudflare는 방문이 많은 정적 사이트와 가벼운 API, Railway는 서버와 데이터베이스 묶음, Render는 계속 켜 두는 서버에 어울립니다. 서울 지역 선택은 Vercel만 가능하고 Railway와 Render는 싱가포르가 가장 가깝습니다.
fig2.png_alt: 무료 요금제 조건 비교표. Vercel Hobby는 개인·비상업용만, Netlify Free는 월 300크레딧, Cloudflare Workers Free는 하루 요청 10만 건과 정적 파일 무료, Railway Free는 월 5달러 사용량, Render Free는 15분 동안 요청이 없으면 잠들고 무료 데이터베이스는 30일 뒤 만료됩니다.
---

# 본문 1

AI에게 부탁해 웹사이트를 만들었습니다. 내 컴퓨터에서는 잘 열립니다. 그런데 친구에게 주소를 보내려고 하면 막힙니다. 아직 내 컴퓨터 안에만 있기 때문입니다.

이때 필요한 것이 배포 서비스입니다. 이 글은 많이 쓰이는 다섯 곳, Vercel과 Netlify, Cloudflare, Railway, Render를 비교합니다. 가격과 조건은 2026년 12월 25일에 각 회사의 공식 문서에서 확인했습니다. 가격은 세금을 뺀 미국 달러 기준입니다.

네 편으로 이어지는 글의 첫 번째입니다. 다음 편에서는 AWS 같은 대형 클라우드를, 그다음 편에서는 카페24와 아임웹 같은 국내 서비스를 다룹니다.

## 다섯 서비스의 공통점

다섯 곳 모두 서버를 직접 설치하고 관리하는 일을 대신해 줍니다. 쓰는 순서도 비슷합니다.

코드를 GitHub에 올리고 배포 서비스와 연결합니다. 그러면 서비스가 코드를 가져가 사이트로 만들고 주소를 하나 내줍니다. 이후 코드를 고쳐 GitHub에 다시 올리면 사이트도 자동으로 바뀝니다.

보안 연결(HTTPS)도 알아서 처리됩니다. 가지고 있는 도메인을 연결할 수 있고, 비밀번호나 API 키는 코드와 따로 보관합니다. 새 버전에 문제가 생기면 이전 버전으로 되돌리는 기능도 있습니다.

모두 무료로 시작할 수 있고, 많이 쓰면 요금이 올라갑니다. 여기까지는 어디를 골라도 크게 다르지 않습니다.

## 가장 큰 차이는 서버가 켜져 있는 방식

사이트는 크게 두 종류로 나뉩니다.

정적 사이트는 미리 만들어 둔 파일을 그대로 보여 줍니다. 학원 소개, 포트폴리오, 행사 안내가 여기에 속합니다. 동적 서비스는 로그인하거나 글을 저장하는 것처럼, 요청이 올 때마다 서버가 일을 합니다.

Vercel과 Netlify, Cloudflare는 정적 파일을 빠르게 보여 주는 데서 출발했습니다. 서버가 할 일은 주로 함수라는 작은 조각으로 처리합니다. 요청이 오면 잠깐 실행되고 끝나는 방식입니다.

Railway와 Render는 프로그램을 계속 켜 두는 쪽에 가깝습니다. 채팅 서버나 디스코드 봇, 오래 걸리는 작업, 데이터베이스를 한곳에서 돌리기 좋습니다.

경계는 점점 흐려지고 있습니다. Netlify는 계속 켜 두는 Node.js 서버를 시험 제공하고 있고, Cloudflare는 유료 요금제에서 컨테이너를 돌릴 수 있습니다. Railway와 Render도 정적 사이트를 무료로 올려 줍니다. 그래도 각자 잘하는 일은 아직 구분됩니다.

# 본문 2

## 서비스별로 보면

Vercel은 Next.js를 만든 회사가 운영합니다. Next.js로 만든 사이트라면 설정할 것이 가장 적습니다. 함수가 실행될 지역으로 서울을 고를 수 있다는 점도 국내 사용자에게는 장점입니다. 데이터베이스는 Neon이나 Supabase 같은 외부 서비스를 연결해서 씁니다.

Netlify는 정적 사이트와 소개 페이지에 잘 맞습니다. 문의 양식을 받는 기능이 있어 간단한 신청 페이지를 만들 때 편합니다. 요금은 크레딧 하나로 계산합니다. 배포할 때도, 방문자가 데이터를 내려받을 때도 같은 크레딧이 줄어듭니다.

Cloudflare는 정적 파일 요청에 요금을 매기지 않습니다. 이미지나 게임처럼 방문자가 많이 내려받는 사이트에서 차이가 큽니다. 예전에는 Pages라는 이름으로 많이 소개됐지만, 지금 공식 문서는 새 프로젝트를 Workers로 시작하라고 안내합니다. 오래된 설명을 따라 할 때 주의할 부분입니다.

Railway는 웹 서버와 데이터베이스를 한 프로젝트 안에 나란히 놓고 연결합니다. PostgreSQL, MySQL, Redis, MongoDB를 바로 추가할 수 있습니다. 요금은 메모리와 CPU를 쓴 만큼 계산합니다.

Render는 웹 서버, 데이터베이스, 예약 작업을 종류별로 골라 만듭니다. 사양마다 월 가격이 정해져 있어서 비용을 예상하기 쉽습니다. 가장 작은 유료 서버가 월 7달러입니다.

Railway와 Render에는 아직 서울 지역이 없습니다. 한국에서 쓰는 서비스라면 가장 가까운 싱가포르를 고르게 됩니다.

## 무료 요금제에서 꼭 확인할 조건

무료라는 말은 같아도 조건은 꽤 다릅니다.

# 본문 3

Vercel의 무료 요금제 Hobby는 개인적이고 비상업적인 용도로만 쓸 수 있습니다. 가게나 학원 홈페이지를 올리려면 월 20달러인 Pro가 필요합니다. 약관에는 Hobby 이용자의 콘텐츠를 AI 학습에 쓸 수 있다는 내용도 있습니다. 원하지 않으면 계정 설정에서 끌 수 있습니다.

Netlify의 무료 크레딧은 한 달 300입니다. 실제 사이트에 한 번 배포할 때 15크레딧이 들기 때문에, 다른 사용량이 없어도 배포 20번이면 다 씁니다. AI와 함께 조금씩 고치며 자꾸 올리는 분이라면 금방 닿는 숫자입니다. 확인용 미리보기 배포는 횟수 제한이 없으니, 여러 번 고친 뒤 한 번에 공개하는 편이 낫습니다.

Render의 무료 서버는 15분 동안 접속이 없으면 잠듭니다. 다음 사람이 들어오면 깨어나는 데 1분쯤 걸립니다. 더 조심할 것은 무료 데이터베이스입니다. 만든 지 30일이 지나면 만료되고, 14일 안에 유료로 바꾸지 않으면 데이터까지 지워집니다.

Railway의 무료 요금제도 접속이 없으면 잠듭니다. 매달 5달러어치 사용량이 주어지고, 다 쓰면 다음 달까지 서비스가 멈춥니다. 저장한 데이터는 남아 있습니다.

## 어떤 걸 고르면 될까요

아래는 위 내용을 바탕으로 한 제안입니다.

Next.js로 만든 개인 작품이라면 Vercel이 가장 간단합니다. 포트폴리오나 행사 안내처럼 파일만 보여 주는 사이트라면 Cloudflare나 Netlify로 충분합니다. 방문자가 많거나 용량이 크다면 Cloudflare부터 살펴보세요.

로그인과 저장 기능이 있고 데이터베이스까지 한곳에 두고 싶다면 Railway가 편합니다. 계속 켜 두어야 하고 매달 비용이 일정하면 좋겠다는 분에게는 Render의 유료 서버가 맞습니다.

## 화면은 Vercel, 서버는 Railway처럼 나눠 써도 되나요

됩니다. 화면은 Vercel에 두고, 계속 켜 두어야 하는 서버는 Railway나 Render에 두는 구성은 흔히 쓰입니다. 관리할 곳과 요금 청구서가 늘어나니, 처음에는 한곳에서 시작하고 필요할 때 나누는 편을 권합니다.

## 나중에 다른 서비스로 옮길 수 있나요

정적 사이트는 비교적 쉽게 옮깁니다. 특정 회사의 전용 기능을 많이 쓸수록 어려워집니다. 도메인은 배포 서비스와 별개로 관리하고, 데이터베이스는 PostgreSQL처럼 여러 곳에서 쓰는 종류를 고르면 옮길 때 고생이 줄어듭니다.

## 갑자기 방문자가 몰리면 요금이 많이 나오나요

무료 요금제는 대체로 추가 요금을 받는 대신 서비스를 멈춥니다. 다만 Render처럼 결제 수단을 등록해 두면 초과분이 청구되는 곳도 있습니다. 카드를 등록했다면 사용량 알림과 지출 한도 설정부터 찾아보세요.

## 다음 편

더 크고 복잡한 서비스는 AWS, Google Cloud, Azure에서 운영하는 경우가 많습니다. 세 곳이 어떻게 다른지는 다음 글에서 이어집니다.
https://www.letscoding.kr/blog/aws-gcp-azure-compared

## 출처

Vercel 요금, Hobby 요금제, 이용약관, 지역
https://vercel.com/pricing
https://vercel.com/docs/plans/hobby
https://vercel.com/legal/terms
https://vercel.com/docs/regions

Netlify 요금과 크레딧
https://www.netlify.com/pricing/
https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/how-credits-work/

Cloudflare Workers 요금, Pages 안내, Containers
https://developers.cloudflare.com/workers/platform/pricing/
https://developers.cloudflare.com/pages/
https://developers.cloudflare.com/containers/

Railway 요금, 무료 요금제, 지역
https://docs.railway.com/pricing/plans
https://docs.railway.com/pricing/free-plan
https://docs.railway.com/deployments/regions

Render 무료 이용 조건, 요금, 지역
https://render.com/docs/free
https://render.com/pricing
https://render.com/docs/regions

렛츠코딩앤플레이학원
전북특별자치도 완주군 이서면 출판로 46-5, 301호
063-714-2536
