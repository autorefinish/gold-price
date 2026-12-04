# 구글 플레이 출시 가이드 — Paint Bomb Rush

앱 파일(AAB)은 **GitHub가 자동으로 만들어 줍니다.** Android Studio를 설치할 필요가 없어요.
(원하면 아래 "부록: Android Studio로 직접 빌드" 방법도 쓸 수 있습니다.)

---

## 1단계. 업로드 키 백업 (2분)
받은 `paint-bomb-rush-upload-key.zip`의 압축을 풀면 3개 파일이 있습니다.
- `paint-bomb-rush-upload.jks` — 앱 서명 키
- `keystore-base64.txt` — 같은 키를 글자로 바꾼 것 (GitHub 등록용)
- `GITHUB_SECRETS.txt` — 비밀번호와 등록 방법

**이 3개 파일을 USB나 개인 클라우드에 꼭 백업하세요. 다른 사람에게 보내거나 공개 저장소에 올리면 안 됩니다.**
(잃어버려도 구글 플레이 고객센터에서 키 재설정은 가능하지만 며칠 걸립니다.)

## 2단계. GitHub에 키 등록 (5분)
1. https://github.com/autorefinish/gold-price/settings/secrets/actions 접속
2. **New repository secret** 을 눌러 `GITHUB_SECRETS.txt`에 적힌 4개를 하나씩 등록
   - `PBR_KEYSTORE_BASE64`, `PBR_STORE_PASSWORD`, `PBR_KEY_PASSWORD`, `PBR_KEY_ALIAS`
3. 등록된 값은 GitHub에서도 다시 볼 수 없고 빌드할 때만 쓰입니다.

## 3단계. 앱 파일 만들기 (자동, 약 5~10분)
1. https://github.com/autorefinish/gold-price/actions 접속
2. 왼쪽 **Android release build (Paint Bomb Rush)** → 맨 위 실행 기록 클릭
3. 오른쪽 위 **Re-run all jobs** 클릭 (키 등록 후 처음 한 번만. 이후에는 게임을 고쳐서 올릴 때마다 자동 실행)
4. 초록색 ✔ 가 뜨면 페이지 아래 **Artifacts** 의 `paint-bomb-rush-숫자` 를 다운로드 → 압축 해제
   - `app-release.aab` → 구글 플레이에 올리는 파일
   - `app-release.apk` → 내 안드로이드 폰에 바로 설치해 보는 파일 (설치 시 "출처를 알 수 없는 앱" 허용)

## 4단계. 구글 플레이 콘솔 가입
1. https://play.google.com/console 에서 개발자 계정 생성 (등록비 1회 $25)
2. 계정 유형: **개인**, 본인 인증(신분증) 진행 — 승인까지 며칠 걸릴 수 있음

## 5단계. 앱 만들기
- **앱 만들기** → 앱 이름 `Paint Bomb Rush: Color Mix`, 기본 언어 **English (United States)**, **게임**, **무료**
- 선언 항목 체크 후 만들기

## 6단계. 스토어 등록정보 (파일은 `paint-bomb/store/` 또는 받은 스토어 이미지 zip)
| 항목 | 파일 / 내용 |
|---|---|
| 앱 이름, 간단한 설명, 자세한 설명 | `store-listing.md` (영어·한국어) — 한국어는 "번역 추가"로 등록 |
| 앱 아이콘 512×512 | `play_icon_512.png` |
| 그래픽 이미지 1024×500 | `play_feature_1024x500.png` |
| 휴대전화 스크린샷 | `screenshot_1_title.png` ~ `screenshot_5_shop.png` |
| 카테고리 | 게임 → 아케이드 |
| 연락처 이메일 | chem1046@gmail.com |

## 7단계. 앱 콘텐츠 (정책) 설문
- **개인정보처리방침 URL**: `https://autorefinish.github.io/paint-bomb-rush/privacy-policy.html`
- **광고**: 아니요
- **앱 액세스 권한**: 모든 기능을 제한 없이 사용 가능
- **데이터 보안**: "사용자 데이터를 수집하거나 공유하지 않음" (앱에 인터넷 권한도 없음)
- **콘텐츠 등급**: 카테고리 게임 / 만화풍 판타지 폭력(페인트, 피 없음) / 나머지 모두 "아니요" → 대략 전체이용가
- **타겟층**: 13세 이상 (13세 미만을 포함하면 '가족 정책' 추가 요건이 생김)
- **뉴스 앱 / 정부 앱 / 금융 기능 / 건강**: 아니요

## 8단계. 테스트 후 출시
1. **테스트 → 비공개 테스트** 트랙 만들기 → `app-release.aab` 업로드
   - 처음 업로드할 때 **Play 앱 서명** 사용(기본값)에 동의
2. 2023년 11월 이후 만든 개인 계정은 **테스터 12명 이상이 14일 동안 비공개 테스트**를 해야 프로덕션 신청이 가능합니다.
   - 테스터 이메일 목록(지메일)을 추가하고, 받은 참여 링크를 지인에게 보내 설치하게 하세요.
3. 14일 후 **프로덕션 액세스 신청** → 승인되면 **프로덕션 → 국가/지역: 전체** → 검토 제출 (보통 수일)

## 게임을 업데이트할 때
1. 게임을 고쳐 GitHub에 올리면 3단계 빌드가 자동으로 다시 돌고, 버전 번호도 자동으로 올라갑니다.
2. 새 `app-release.aab`를 플레이 콘솔의 같은 트랙에 **새 버전 만들기**로 올리면 끝.

## 참고
- 패키지 이름 `com.paintbombrush.game`은 첫 업로드 후 바꿀 수 없습니다.
- 현재 설정: targetSdk 36, minSdk 24 (Android 7.0+). 구글의 목표 API 요구사항은 매년 올라가니 콘솔 경고를 확인하세요.
- 랭킹·클라우드 저장은 claude.ai 버전 전용이라 앱에서는 숨겨지고, 진행 상황은 기기에 저장됩니다.
- 50개 언어는 기기 언어에 맞춰 자동 선택되고 시작 화면 🌐 버튼으로 바꿀 수 있습니다. 번역은 AI가 만들었으니 주요 언어는 원어민 검수를 권장합니다.

---

## 부록: Android Studio로 직접 빌드 (선택)
```bash
cd paint-bomb-android
npm install
npm run sync
npm run open
```
Android Studio에서 **Build → Generate Signed App Bundle → Android App Bundle**,
키 파일은 `paint-bomb-rush-upload.jks`, 별칭 `upload`, 비밀번호는 `GITHUB_SECRETS.txt` 참고.
