# 구글 플레이 출시 가이드 — Paint Bomb Rush

이 폴더는 게임을 안드로이드 앱으로 감싼 **Capacitor 프로젝트**입니다.
서명된 AAB(구글 플레이 업로드 파일)는 **본인 PC의 Android Studio에서** 만들어야 합니다.
(SDK 라이선스 동의와 앱 서명 키는 개발자 본인 것이어야 하기 때문입니다.)

## 0. 준비물
- 구글 플레이 콘솔 개발자 계정 (1회 $25) — https://play.google.com/console
- Android Studio 최신 버전 (설치 중 SDK 라이선스 동의)
- Node.js 20 이상, Python 3

## 1. 앱 빌드 준비
```bash
cd paint-bomb-android
npm install
npm run sync        # 게임 파일을 www/로 만들고 android 프로젝트에 복사
npm run open        # Android Studio로 열기 (또는 Android Studio에서 android 폴더 열기)
```
게임(`paint-bomb/index.html`)을 고친 뒤에는 항상 `npm run sync`를 다시 실행하세요.

> 패키지 이름 `com.paintbombrush.game`은 출시 후 바꿀 수 없습니다. 바꾸려면 **첫 업로드 전에**
> `capacitor.config.json`의 `appId`와 `android/app/build.gradle`의 `applicationId`, `namespace`를 같이 바꾸세요.

## 2. 버전
`android/app/build.gradle`의 `versionCode`(업로드할 때마다 +1)와 `versionName`(예: "1.0.0").

## 3. 서명된 AAB 만들기
1. Android Studio 메뉴 **Build → Generate Signed App Bundle / APK → Android App Bundle**
2. **Create new…** 로 업로드 키스토어(.jks) 생성 — 비밀번호와 파일을 **안전한 곳에 백업** (잃어버리면 업데이트가 어려워집니다. 절대 깃에 올리지 마세요)
3. **release** 선택 → 완료되면 `android/app/release/app-release.aab` 생성
4. 먼저 USB로 연결한 폰이나 에뮬레이터에서 ▶ Run 으로 실행해 보세요.

## 4. 플레이 콘솔에서 앱 만들기
- 앱 만들기 → 기본 언어 **English (United States)**, 게임, 무료
- **Play 앱 서명** 사용 (기본값)

## 5. 스토어 등록정보 (파일은 `paint-bomb/store/`)
| 항목 | 파일 / 내용 |
|---|---|
| 앱 이름, 간단한 설명, 자세한 설명 | `store-listing.md` (영어·한국어) — 한국어는 "번역 추가"로 등록 |
| 앱 아이콘 512×512 | `play_icon_512.png` |
| 그래픽 이미지 1024×500 | `play_feature_1024x500.png` |
| 휴대전화 스크린샷 | `screenshot_1_title.png` ~ `screenshot_5_shop.png` |
| 카테고리 | 게임 → 아케이드 |

## 6. 앱 콘텐츠 (정책) 설문
- **개인정보처리방침 URL**: `privacy-policy.html`의 [DEVELOPER NAME], [CONTACT EMAIL]을 채운 뒤 공개 주소에 올리기.
  웹 빌드에 함께 들어가므로 itch.io/깃허브 페이지/본인 사이트 주소 + `/privacy-policy.html` 을 쓰면 됩니다.
- **광고**: 없음
- **데이터 보안**: "사용자 데이터를 수집하거나 공유하지 않음" (앱에 인터넷 권한도 없음)
- **콘텐츠 등급**: 게임 / 만화풍 판타지 폭력(페인트, 피 없음) / 그 외 모두 "아니요" → 대략 전체이용가·PEGI 7
- **타겟층**: 13세 이상 권장 (13세 미만 포함 시 '가족 정책' 추가 요건 발생)
- **뉴스 앱 / 정부 앱 / 금융 기능 / 건강**: 아니요

## 7. 출시
1. **테스트 → 내부 테스트**에 AAB 업로드 후 본인 폰으로 설치 확인
2. 개인 개발자 계정은 정책상 **비공개 테스트(테스터 12명 이상, 14일)** 를 거쳐야 프로덕션 신청이 가능할 수 있습니다 — 콘솔 안내를 따르세요
3. **프로덕션 → 국가/지역: 전체** 선택 → 검토 제출 (보통 수일)

## 참고
- 현재 설정: compileSdk/targetSdk 36, minSdk 24 (Android 7.0+). 구글의 목표 API 요구사항은 매년 올라가니 콘솔 경고를 확인하세요.
- 랭킹·클라우드 저장은 claude.ai 버전 전용이라 앱에서는 숨겨지고, 진행 상황은 기기에 저장됩니다.
- 50개 언어는 기기 언어를 따라 자동 선택되고, 시작 화면 🌐 버튼으로 바꿀 수 있습니다. 번역은 AI가 만들었으므로 주요 시장 언어는 원어민 검수를 권장합니다.
