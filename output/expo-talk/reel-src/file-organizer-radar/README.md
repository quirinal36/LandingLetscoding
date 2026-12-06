# 파일 정리함(File Organizer) · 미래역량 A4

렛츠코딩 라운지 작품 [File Organizer](https://lounge.letscoding.kr/works/hso/fileorganizer)(와우)를 다른 작품과 같은 가로 A4 한 장으로 만든 것이다. 게임 안 이름은 '파일 정리함'이다. 영상 판은 아직 없다.

- 게임 화면: `play-and-capture.mjs`가 Playwright의 chrome-headless-shell을 1440×900(2배)으로 띄워 여섯 서랍을 실제 마우스 드래그로 모두 정리하며 찍은 장면들이 `captures/`에 있다. 조각 자리는 게임의 정답 배치(힌트 윤곽선과 같은 정보)를 따랐고, 큰 조각부터 놓았다. 1·4번째 서랍에서는 힌트 화면과 맞지 않는 자리의 빨간 미리보기도 찍었다.
- 마지막 서랍을 끝내면 게임이 랭킹 등록을 시도하므로 랭킹 SDK(`letscoding-ranking.js`) 요청만 막았다. 그래서 `22-record.png`에는 'SDK가 로드되지 않았어요' 문구가 보이고, 기록 시간도 자동 조작 속도라 실제 플레이 시간이 아니다.
- A4 판에는 `13-4-dragging.png`(4번째 서랍, 조각을 끌어 놓는 중)에서 게임 부분 2040×1440만 잘라 쓴다. 화면 구성은 [나이트 런](../knight-run-radar/README.md)과 같고, 강조색은 게임의 산호색(`#ff8f70`)이다. 만든 학생의 나이를 몰라 '만든 사람' 줄은 뺐다.
- 레이더(제안 점수, 5점 만점): 문제해결력 4, 기획력 4, 공감능력 4, 융합적 사고 5, AI 활용능력 3, 심미적 감성 5. 점수는 `print-a4.html`의 `SKILLS` 배열에서 바꾼다.

```sh
node play-and-capture.mjs captures 1440x900 6   # 다시 플레이하며 찍기(선택, 서랍은 매번 무작위)
sh export-a4-pdf.sh   # → ../../파일 정리함 - 미래역량 A4.pdf
```
