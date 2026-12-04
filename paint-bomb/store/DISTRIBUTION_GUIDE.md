# 세계 게임 사이트 업로드 가이드 — Paint Bomb Rush

모든 사이트에 같은 파일을 씁니다.
- **`paint-bomb-rush-web.zip`** — 여러 파일로 된 웹 버전 (itch.io, Game Jolt, Newgrounds, CrazyGames)
- **`paint-bomb-rush-single.html`** — 파일 하나로 합친 버전 (파일 1개만 받는 사이트용, 인터넷 없이도 실행)
- 이미지: `itch_cover_630x500.png`(커버), `play_icon_512.png`(아이콘), `screenshot_*.jpg`(스크린샷)
- 설명 글: `store-listing.md` 영어 설명 (itch.io에 붙여 넣은 것과 같은 글)

| 사이트 | 상태 | 이용자 | 난이도 | 수익 |
|---|---|---|---|---|
| itch.io | ✅ 공개 완료 | 인디 게이머 | — | 후원 |
| Higgsfield 커뮤니티 | ✅ 게시 (Claude가 직접) | 크리에이터 | — | — |
| GitHub Pages | ✅ 공개 완료 (autorefinish.github.io/paint-bomb-rush) | 누구나 (내 웹 주소) | — | — |
| YouTube Shorts | ✅ 게시 (youtube.com/shorts/eN05yezdnQ4) | 홍보 영상 | — | — |
| Game Jolt | 크리에이터 신청함 (승인 대기) | 인디 게이머, 청소년 | 쉬움 (10분) | 광고 수익 공유(선택) |
| Newgrounds | ✅ 공개 (newgrounds.com/portal/view/1065940, 심사 중) | 북미 웹게임 팬 | 쉬움 (10분) | 광고 수익 공유(선택) |
| CrazyGames | 심사 신청 | 월 3천만 명+ 전 세계 | 보통 (심사 1~3주) | 광고 수익 공유 |
| Google Play | 진행 중 | 안드로이드 전체 | `PLAY_STORE_GUIDE.md` | — |

---

## 0. GitHub Pages (내 무료 웹 주소)
게임 파일은 별도 저장소 `autorefinish/paint-bomb-rush` 의 main 브랜치에 있습니다. 한 번만 켜면 됩니다.
1. https://github.com/autorefinish/paint-bomb-rush/settings/pages
2. **Source: Deploy from a branch**, Branch: **main** / **(root)** → **Save**
3. 1~2분 뒤 주소: **https://autorefinish.github.io/paint-bomb-rush/**
   (개인정보처리방침: https://autorefinish.github.io/paint-bomb-rush/privacy-policy.html — 구글 플레이에 쓰기 좋음)

## 1. Game Jolt (gamejolt.com)
1. 가입 → 오른쪽 위 **+** → **Add Game**
2. Title `Paint Bomb Rush`, 설명 붙여 넣기, Category **Shooter**, Engine **HTML5**, Content: 만화 폭력(Mild cartoon)
3. **Packages → Add package → New release** → `paint-bomb-rush-web.zip` 업로드 → **Browser (HTML)** 선택
4. 화면 크기 `420 × 760`
5. 썸네일·헤더·스크린샷 업로드 → **Publish**

## 2. Newgrounds (newgrounds.com)
1. 가입 → **Upload → Game**
2. `paint-bomb-rush-web.zip` 업로드 (index.html이 zip 맨 위에 있으므로 그대로 됨)
3. 크기 **Width 420, Height 760**, ☑ Allow fullscreen
4. 아이콘(`play_icon_512.png`), 제목·설명, 장르 **Shooter - Other**, 등급 **E (Everyone)**
5. 저작권/AI 사용 질문에 사실대로 표시 → **Submit**

## 3. CrazyGames (developer.crazygames.com) — 가장 큰 무료 웹게임 사이트
1. **Developer Portal** 가입 → **Submit game**
2. `paint-bomb-rush-web.zip` 업로드, 방향 **Portrait**, 모바일 지원 ☑
3. 커버(가로형 이미지가 필요하면 `play_feature_1024x500.png` 사용), 설명, 태그 입력
4. 제출하면 **기본 출시(Basic Launch)** 심사 → 좋은 반응이면 **정식 출시(Full Launch)** 로 승격
   - 정식 출시와 광고 수익을 위해서는 CrazyGames SDK(광고·로딩 이벤트) 연동을 요구합니다.
     심사에서 요청이 오면 말씀해 주세요. 게임에 SDK를 넣은 버전을 만들어 드립니다.

## 4. 그 밖에 (나중에)
- **Poki**: 초청/심사제. poki.com/developers 에서 신청 후 연락이 오면 진행
- **GameDistribution**: 수백 개 사이트에 자동 배포되지만 광고 SDK 연동 필수 → 원하시면 연동 버전 제작

## 공통 주의사항
- 모든 사이트에 **AI 생성 콘텐츠(그림·음악·번역·코드)** 사용을 사실대로 표시하세요.
- 게임을 고치면 각 사이트에 같은 zip을 다시 올리면 됩니다.
- 링크가 생기면 itch.io 설명란 아래에 "Also on: Game Jolt / Newgrounds / CrazyGames" 로 서로 연결하면 좋습니다.
