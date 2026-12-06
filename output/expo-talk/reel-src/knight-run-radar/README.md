# 나이트 런 · 미래역량 A4

렛츠코딩 라운지 작품 [나이트 런(Knight Run)](https://lounge.letscoding.kr/works/geunwoo/mathquiz)(Paul0510)을 다른 세 작품과 같은 가로 A4 한 장으로 만든 것이다. 영상 판은 아직 없다.

- 게임 화면: `play-and-capture.mjs`가 Playwright의 chrome-headless-shell을 띄워 고등학교 1학년 난이도를 실제 키 입력(←·→·Space)으로 19문제 플레이하며 찍은 장면들이 `captures/`에 있다(4번 문제는 오답 장면을 보려고 일부러 틀렸다). A4 판에는 `08-boss-appears.png`(보스 등장, 문제 x² - 64)를 쓴다. 게임 오버까지 가면 랭킹 등록을 시도하므로 그 전에 멈춘다.
- 화면 구성은 [베지에 라이더](../bezier-rider-radar/README.md#가로-a4-pdf)와 같고, 강조색은 코인의 금빛(`#ffc857`)이다. 게임 화면이 밝아 바탕에 녹이지 않고 둥근 화면으로 띄웠다. 만든 학생의 나이를 몰라 '만든 사람' 줄은 뺐다.
- 레이더(제안 점수, 5점 만점): 문제해결력 4, 기획력 5, 공감능력 4, 융합적 사고 4, AI 활용능력 3, 심미적 감성 3. 점수는 `print-a4.html`의 `SKILLS` 배열에서 바꾼다.

```sh
node play-and-capture.mjs captures H1 '{"total":19,"wrong":[4],"capture":[2,4,12,18]}'   # 다시 플레이하며 찍기(선택)
sh export-a4-pdf.sh   # → ../../나이트 런 - 미래역량 A4.pdf
```
