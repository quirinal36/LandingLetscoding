---
slug: aws-gcp-azure-compared
category: info
title: AWS · Google Cloud · Azure 비교, 세 클라우드의 공통점과 차이점
summary: AWS, Google Cloud, Azure는 무엇이 같고 어떻게 다를까요? 이름만 다른 서비스를 짝지어 보고, 무료 크레딧과 요금 폭탄을 막는 방법까지 2026년 12월 25일 공식 문서로 정리했습니다.
author_name: 이형구
author_title: 렛츠코딩앤플레이학원 원장
cover: cover.png
cover_image_alt: 서버, 저장소, 데이터베이스 모양의 블록이 쌓인 세 개의 탑. 제목은 AWS, Google Cloud, Azure 뭐가 다를까.
blocks: text, fig1.png, text, fig2.png, text
fig1.png_alt: 세 클라우드의 서비스 이름 대응표. 가상 서버는 EC2, Compute Engine, Virtual Machines. 파일 저장소는 S3, Cloud Storage, Blob Storage. 데이터베이스는 RDS, Cloud SQL, Azure SQL과 Azure Database. 함수는 Lambda, Cloud Run functions, Azure Functions. 컨테이너 앱은 ECS Express Mode, Cloud Run, Container Apps. 웹사이트 배포는 Amplify Hosting, Firebase App Hosting, Static Web Apps.
fig2.png_alt: 신규 가입 무료 혜택 비교표. AWS는 가입 시 100달러에 활동 완료 시 최대 100달러 추가, 무료 계정 플랜은 최대 6개월. Google Cloud는 300달러를 90일 동안. Azure는 200달러를 30일 동안 쓰고 일부 서비스는 12개월 무료. 세 곳 모두 월 한도 안에서 계속 무료인 서비스가 따로 있습니다.
---

# 본문 1

앞 글에서 Vercel과 Railway 같은 배포 서비스를 비교했습니다. 코드를 연결하면 나머지를 알아서 해 주는 곳들이었습니다.
https://www.letscoding.kr/blog/web-deploy-platforms-compared

이번에는 AWS, Google Cloud(GCP), Azure입니다. 완성된 주방을 빌려주는 곳이 앞 글의 서비스라면, 이쪽은 주방 설비를 하나하나 골라 직접 꾸미는 곳입니다. 할 수 있는 일이 훨씬 많고, 직접 정해야 할 것도 많습니다.

내용은 2026년 12월 25일에 확인한 공식 문서를 바탕으로 정리했습니다. 가격은 미국 달러입니다.

## 세 클라우드의 공통점

세 곳 모두 서버, 저장 공간, 데이터베이스, 네트워크, 보안, AI까지 컴퓨터로 하는 일 대부분을 빌려줍니다. 건물이나 장비를 사지 않고 쓴 만큼 돈을 냅니다. 갑자기 사용자가 늘면 서버를 늘리고, 줄어들면 다시 줄일 수 있습니다.

세 곳 모두 서울에 데이터센터 지역이 있습니다. 한국 사용자를 대상으로 하는 서비스라면 서울을 골라 응답 속도를 줄이고 데이터를 국내에 둘 수 있습니다.

책임도 나눠 집니다. 건물과 장비의 안전은 클라우드 회사가 맡습니다. 누구에게 접근을 허용할지, 저장소를 공개할지 말지는 쓰는 사람이 정합니다. 설정 실수로 생긴 사고는 클라우드 회사가 막아 주지 못합니다.

## 이름이 달라서 헷갈리는 서비스

처음 보면 이름 때문에 어렵습니다. 하는 일로 짝을 지어 보면 한결 낫습니다.

# 본문 2

한 곳에서 익힌 개념은 다른 곳에서도 거의 통합니다. EC2로 가상 서버를 만들어 본 사람은 Compute Engine 화면에서도 무엇을 골라야 할지 짐작할 수 있습니다.

이 표에는 최근 바뀐 부분이 하나 있습니다. AWS에서 컨테이너를 간단히 올릴 때 많이 소개되던 App Runner는 이제 신규 고객을 받지 않습니다. AWS는 대신 ECS Express Mode를 권합니다. 예전 강의나 AI의 답변에는 App Runner가 그대로 나올 수 있으니 참고하세요.

## 차이는 어디서 날까

규모부터 보면 AWS가 앞섭니다. 시장조사업체 시너지리서치그룹이 집계한 2026년 3분기 세계 점유율은 AWS 26%, Microsoft 19%, Google Cloud 16%입니다. 1년 전보다 AWS는 3%포인트 줄고 Google Cloud는 3%포인트 늘었습니다.

이용자가 많다는 것은 자료가 많다는 뜻이기도 합니다. AWS는 강의, 책, 채용 공고에서 가장 자주 만나게 됩니다. 서비스 종류가 많아 처음에는 무엇을 골라야 할지 헷갈리기 쉽습니다.

Google Cloud는 데이터 분석과 컨테이너 쪽에서 자주 선택됩니다. 대용량 분석 도구 BigQuery가 대표적입니다. Firebase와 이어져 있어 모바일 앱이나 작은 웹 서비스를 시작할 때도 접근하기 쉽습니다.

Azure는 Microsoft 제품을 이미 쓰는 조직에 잘 맞습니다. 회사 계정과 윈도우 서버, SQL Server, Microsoft 365를 함께 관리하기 편합니다. 기업과 기관에서 자주 검토하는 이유입니다.

## 무료 혜택 비교

# 본문 3

AWS의 무료 계정 플랜은 6개월이 지나거나 크레딧을 다 쓰면 끝납니다. 그 전에 유료 플랜으로 바꾸지 않으면 요금은 나오지 않습니다. Google Cloud도 체험 기간에는 요금을 청구하지 않지만, 체험이 끝날 때까지 유료로 전환하지 않으면 서비스가 멈춥니다.

지역도 확인해야 합니다. Google Cloud가 계속 무료로 주는 작은 서버는 미국의 세 지역에서만 해당합니다. 서울에 만들면 무료가 아닙니다.

학생이라면 Azure for Students도 있습니다. 학교 이메일로 가입하면 신용카드 없이 100달러 크레딧을 받습니다.

## 요금이 걱정된다면 먼저 할 일

이 서비스들은 자동으로 멈추지 않는 것이 기본입니다. 연습으로 켜 둔 서버를 잊으면 그대로 요금이 쌓입니다.

세 곳 모두 예산을 정해 두고 알림을 받는 기능이 있습니다. 여기서 오해하기 쉬운 것이 있습니다. Google Cloud 공식 문서는 예산을 설정해도 사용량이나 지출이 자동으로 제한되지는 않는다고 경고합니다. Azure의 예산도 알림만 보내고 자원은 계속 돌아갑니다. 알림은 화재경보기에 가깝습니다. 울리면 직접 가서 꺼야 합니다.

계정을 만들면 예산 알림부터 걸어 두세요. 관리자 계정에는 2단계 인증을 켜고, 연습이 끝나면 만든 것을 지우는 습관이 필요합니다. API 키나 비밀번호를 GitHub에 올리지 않는 것도 중요합니다. 유출된 키로 다른 사람이 서버를 만들면 그 요금이 내 계정으로 청구될 수 있습니다.

매달 같은 금액을 내고 싶다면 AWS의 Lightsail이 있습니다. 작은 서버를 월 5달러부터 정액으로 빌려줍니다. 서울 지역도 지원합니다. 다만 정해진 전송량을 넘기면 추가 요금이 붙을 수 있습니다.

## 어떤 걸 고르면 될까요

아래는 판단을 돕기 위한 제안입니다.

회사나 학교에서 이미 쓰는 곳이 있다면 그곳을 따르는 편이 좋습니다. 물어볼 사람이 있다는 것이 큰 차이를 만듭니다. 정해진 곳이 없고 취업까지 생각한다면 자료가 많은 AWS가 무난합니다.

컨테이너로 만든 앱을 간단히 올리거나 데이터를 분석하려면 Google Cloud의 Cloud Run과 BigQuery부터 살펴보세요. Microsoft 365와 윈도우 서버 중심의 조직이라면 Azure가 자연스럽습니다.

## 개인 홈페이지에도 AWS가 필요한가요

대개는 필요하지 않습니다. 소개 페이지나 작은 서비스라면 앞 글에서 다룬 배포 서비스가 훨씬 간단합니다. 클라우드 공부가 목적이거나, 서버 구성과 보안을 직접 정해야 할 때 선택하면 됩니다.

## 세 곳을 모두 배워야 하나요

한 곳만 제대로 익혀도 됩니다. 가상 서버, 저장소, 네트워크, 권한이라는 개념은 같습니다. 하나를 익힌 뒤 위의 대응표를 보면 나머지는 이름을 새로 외우는 일에 가깝습니다.

## Vercel이나 Railway를 쓰다가 옮겨야 하는 때는 언제인가요

사용자 수만으로 정해지지는 않습니다. 회사 내부망과 연결해야 하거나, 보안 규정을 맞춰야 하거나, 매달 내는 돈이 직접 운영하는 비용보다 커졌을 때 검토합니다. 직접 운영하는 비용에는 관리하는 사람의 시간도 넣어야 합니다.

## 다음 편

쇼핑몰이나 가게 홈페이지가 목적이라면 이야기가 또 달라집니다. 카페24, 아임웹, 스마트스토어 같은 국내 서비스를 다음 글에서 정리했습니다.
https://www.letscoding.kr/blog/korean-website-platforms-compared

## 출처

AWS 프리 티어, 서울 리전, Lightsail 요금, App Runner 신규 가입 종료
https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier.html
https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
https://aws.amazon.com/ko/lightsail/pricing/
https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html

Google Cloud 무료 프로그램, 예산 알림, AWS·Azure 서비스 비교
https://docs.cloud.google.com/free/docs/free-cloud-features?hl=ko
https://docs.cloud.google.com/billing/docs/how-to/budgets?hl=ko
https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison?hl=ko

Azure 무료 계정, 학생 혜택, 예산, 지역
https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/create-free-services
https://azure.microsoft.com/en-us/pricing/free-services
https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
https://learn.microsoft.com/en-us/azure/reliability/regions-list

2026년 3분기 점유율, CRN Asia가 보도한 시너지리서치그룹 집계
https://www.crnasia.com/news-network/2026/cloud-market-share-q3-google-cloud-gains-as-aws-loses-ground-anthropic-and-spacex-crack-into-top-10

렛츠코딩앤플레이학원
전북특별자치도 완주군 이서면 출판로 46-5, 301호
063-714-2536
