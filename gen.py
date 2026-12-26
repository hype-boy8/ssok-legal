#!/usr/bin/env python3
"""쏙 개인정보 처리방침 · 이용약관 · 고객 지원 정적 페이지 생성기.

    python3 gen.py      # 이 폴더에 index.html · privacy.html · terms.html · support.html 을 만든다

문장은 이 파일 안에만 있다. 고칠 때는 여기를 고치고 다시 돌린다.
앱(data/Links.kt · iOS)과 Play Console · App Store Connect 가 이 주소를 가리킨다 — 주소(파일 이름)를 바꾸지 말 것.
    https://hype-boy8.github.io/ssok-legal/privacy.html   개인정보 처리방침
    https://hype-boy8.github.io/ssok-legal/terms.html     이용약관
    https://hype-boy8.github.io/ssok-legal/support.html   고객 지원(App Store Support URL)

문단 표기 규칙
    "문장"            → 문단
    ["항목", ...]     → 글머리표 목록
    "### 소제목"      → 작은 제목(안드로이드 / 아이폰처럼 플랫폼을 나눌 때)
    문장 속 https://… 주소와 메일 주소는 저절로 링크가 된다.
"""

import html
import pathlib
import re

OUT = pathlib.Path(__file__).resolve().parent
EFFECTIVE_KO = "2026년 12월 21일"
EFFECTIVE_EN = "December 21, 2026"
# 개인정보 처리방침과 약관의 시행일은 두 언어에 각각 맞춘다.
PRIVACY_EFFECTIVE_KO = "2026년 12월 26일"
PRIVACY_EFFECTIVE_EN = "December 26, 2026"
CONTACT = "planarfigure@gmail.com"
APP_KO = "쏙"
APP_EN = "ssok"
STORE_NAME_KO = "쏙 - 스크린샷 정리 · 캡처 보관함"
STORE_NAME_EN = "ssok - Screenshot Organizer"
APPLE_EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
APPLE_REFUND = "https://reportaproblem.apple.com"
PLAY_REFUND_KO = "https://support.google.com/googleplay/answer/2479637?hl=ko"
PLAY_REFUND_EN = "https://support.google.com/googleplay/answer/2479637?hl=en"

CSS = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body {
  margin: 0; background: #F8F6F2; color: #2B2433;
  font-family: -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo',
               'Malgun Gothic', 'Noto Sans KR', sans-serif;
  line-height: 1.7; word-break: keep-all; overflow-wrap: anywhere;
}
.wrap { max-width: 720px; margin: 0 auto; padding: 40px 20px 80px; }
h1 { font-size: 26px; font-weight: 800; letter-spacing: -0.5px; margin: 0 0 6px; color: #5F3FBF; }
.meta { color: #6E6E76; font-size: 14px; margin: 0 0 32px; }
h2 { font-size: 17px; font-weight: 700; margin: 32px 0 8px; }
h3 { font-size: 15px; font-weight: 700; margin: 16px 0 4px; color: #2B2433; }
p, li { color: #51446B; font-size: 15px; }
p { margin: 0 0 8px; }
ul { margin: 0 0 8px; padding-left: 20px; }
a { color: #6A40CF; }
nav { margin: 0 0 32px; display: flex; gap: 8px; flex-wrap: wrap; }
nav a { padding: 8px 16px; border-radius: 999px; background: #fff; color: #2B2433;
        text-decoration: none; font-size: 14px; box-shadow: 0 1px 3px rgba(43,36,51,.08); }
nav a[aria-current] { background: #6A40CF; color: #fff; }
.lang { margin-top: 64px; padding-top: 24px; border-top: 1px solid #E6E6E6; }
footer { margin-top: 56px; color: #6E6E76; font-size: 13px; }
"""

# ── 개인정보 처리방침 ────────────────────────────────────────────────

PRIVACY_KO = [
    ("1. 요약",
     ["쏙(이하 \"앱\")은 나중에 쓸 스크린샷과 사진 기록을 휴대폰 안에서 정리하는 앱입니다. "
      "이 방침은 안드로이드(Google Play)와 아이폰(App Store) 앱 모두에 적용됩니다.",
      ["쏙은 개발자 서버나 회원가입, 로그인, 광고 없이 작동합니다.",
       "안드로이드와 아이폰 모두 새 버전에서는 ‘내 사용 요약’에 쓰던 일별 사용 횟수를 기록하지 않습니다.",
       "앱이 사진이나 사용 기록을 개발자에게 자동으로 보내지 않습니다."],
      "권한, 인터넷 연결, 백업처럼 플랫폼마다 다른 부분은 아래에 안드로이드와 아이폰으로 나눠 적었습니다."]),
    ("2. 개발자가 수집하는 정보",
     ["앱은 개발자에게 정보를 자동으로 보내지 않습니다. 직접 메일을 보내면 개발자가 발신 주소와 보낸 내용을 받습니다. 메일 종류별로 앱이 초안에 넣는 내용은 6항에서 확인할 수 있습니다."]),
    ("3. 앱이 기기 안에 저장하는 정보",
     ["쏙은 사진과 분류 기록을 기기의 앱 전용 공간에서 관리합니다. 백업과 기기 이전은 9항에서 설명합니다.",
      "안드로이드와 아이폰의 예시 체험에서는 사진 접근 권한 없이 예시 쿠폰이나 레시피를 담고 다시 찾아볼 수 있습니다. 예시는 실제 보관함에 저장되지 않으며 체험으로 구독이 시작되거나 무료 횟수가 줄어들지 않습니다.",
      ["분류 기록: 어떤 사진을 어느 폴더에 넣었는지, 이용자가 정한 날짜·장소 이름, 끝냄 여부",
       "사진에서 읽은 글자: 검색과 날짜·장소 이름 후보를 위해 기기 안에서 읽은 글자 일부",
       "앱에서 찍은 사진: 앱 안 카메라로 찍은 기록 사진(갤러리나 사진 앱에는 저장되지 않습니다)",
       "설정값: 폴더 이름과 순서, 알림 시점, 화면 언어 등"],
      "### 첫 저장 안내와 주말 알림을 지원하는 버전",
      "첫 저장 안내는 기기에 저장한 사진과 폴더 정보로 다시 여는 방법을 보여 줍니다. 안내를 닫거나 사진을 열면 다시 표시하지 않습니다.",
      "‘주말에 다시 보기’는 기본적으로 꺼져 있습니다. 이용자가 켜면 최근 담은 시각과 폴더, 날짜와 알림 예약 상태를 기기 안에서 확인합니다. 같은 내용을 반복하지 않도록 마지막 알림 시점과 예약 정보를 이용합니다. 레시피나 장소를 최근에 열었다면 자동 알림을 쉬기 위한 시점 하나만 별도로 기기에 저장합니다. 이 정보는 개발자에게 보내지 않습니다. 알림에 사진이나 제목을 표시하지 않으며 설정에서 언제든 끌 수 있습니다.",
      "### 설정에 ‘내 사용 요약’이 있는 이전 버전",
      "‘설정 → 내 사용 요약’에서 기기 날짜 기준으로 오늘을 포함한 최근 28일의 합계와 날짜별 횟수를 볼 수 있습니다. 기록은 기본으로 켜져 있습니다.",
      ["쏙을 연 날, 사진 전체 접근을 허용하고 쓴 날, 예시를 폴더에서 다시 열어 본 날을 각각 셉니다.",
       "처음 폴더에 담은 캡처 수와 알림을 설정한 횟수를 셉니다. 첫 정리에서 담은 캡처도 포함하므로 무료 횟수 사용량과 다를 수 있습니다. 담아 둔 캡처를 다시 연 횟수와 그중 이전 날짜에 담은 캡처를 연 횟수도 셉니다.",
       "무료 횟수가 부족했던 날, 프로 화면을 본 날, 결제를 시도한 날을 각각 셉니다. 구매 버튼을 누르면 결제 창이 열리지 않거나 결제를 취소해도 시도한 날로 기록될 수 있습니다."],
      "사용 요약에는 날짜와 항목별 횟수만 기록합니다. 사진, 사진에서 읽은 글자, 파일 경로, 정확한 시각, 사용자나 기기의 식별자, 결제 결과나 금액은 기록하지 않습니다.",
      "### 안드로이드",
      "갤러리의 스크린샷을 쏙 폴더에 담으면 앱이 원본의 위치와 분류를 기록합니다. 갤러리의 원본은 그대로 두며 파일 관리자에 새 폴더나 사본을 만들지 않습니다.",
      "### 아이폰",
      ["사진 앱에서 모아 온 스크린샷은 사진 보관함의 참조(식별자)로 연결합니다. 앱에서 직접 고른 사진도 원본을 연결할 수 있으면 참조를 쓰고, 연결할 수 없으면 앱 전용 공간에 사본을 저장합니다.",
       "공유 메뉴나 단축어로 전달한 사진은 앱 전용 공간에 사본으로 저장합니다. ‘쏙 바로 담기’ 단축어로 찍은 화면과 쏙 카메라로 찍은 사진은 사진 앱에 따로 저장되지 않습니다.",
       "앱, 공유 메뉴의 쏙, 위젯이 같은 기록을 보도록 기기 안의 공유 저장 공간(App Group)을 씁니다. 기기 백업에 포함될 수 있는 정보는 9항에서 설명합니다."]]),
    ("4. 기기 안에서만 처리하는 기능",
     [["사진 속 글자·바코드 인식: 기기 안의 인식 기능으로 처리합니다(안드로이드는 기기 안 인식 모델, 아이폰은 Apple Vision).",
       "사진에서 읽은 날짜와 장소 이름은 후보로 제시합니다. 쿠폰의 날짜 후보가 가까워지면 날짜가 맞는지 기기 알림으로 물을 수 있습니다. 기한 알림에는 직접 확인한 날짜를 씁니다.",
       "읽어주기(요리 모드): 기기에 설치된 음성 합성 기능을 사용합니다.",
       "음성 명령(요리 모드): 기기 안 음성 인식만 사용합니다. 기기가 이를 지원하지 않으면 음성 명령을 켜지 않습니다.",
       "알림: 기기 안에서 예약하는 알림입니다. 알림을 보내는 서버는 없습니다."]]),
    ("5. 요청하는 권한과 쓰는 곳",
     ["권한은 휴대폰 설정에서 언제든 끌 수 있습니다. 끈 권한과 관련된 기능만 멈추고 나머지는 계속 쓸 수 있습니다.",
      "### 안드로이드",
      ["사진: 새 스크린샷을 감지하고 담아 둔 사진을 보여 주기 위해",
       "알림: 캡처 직후 폴더 고르기, 날짜 확인과 기한 알림, 직접 고른 다시 보기 알림, 감지 상태 표시를 위해",
       "다른 앱 위에 표시(선택): 캡처 직후 화면 구석에 폴더 버튼을 띄우기 위해",
       "카메라: 앱 안에서 기록 사진을 찍기 위해",
       "마이크: 요리 모드에서 \"다음\", \"다시\" 같은 짧은 음성 명령을 알아듣기 위해",
       "정확한 알람 및 리마인더(선택): 이용자가 설정한 요리 타이머를 앱을 벗어난 뒤에도 정해진 시각에 알리기 위해 사용합니다. 휴대폰 설정에서 켜거나 끌 수 있으며, 알림 권한이나 기기 설정에 따라 알림이 제한될 수 있습니다.",
       "미디어 관리: 이용자가 \"갤러리에서 삭제\"를 고른 사진을 휴대폰 휴지통으로 옮기기 위해",
       "그 밖에 진동, 재부팅 후 감지 다시 켜기, 백그라운드 감지 유지, 네트워크 연결 상태 확인(인터넷 사용 권한이 아닙니다), Google Play 결제 연결"],
      "### 아이폰",
      ["사진 보관함에서 사진을 보여 주고 선택한 사진을 담는 데 사진 접근 권한을 씁니다. 선택한 사진만 허용하면 그 사진에만 접근합니다. 전체 접근을 허용하면 첫 정리를 위해 기존 스크린샷을 찾습니다. 새 캡처 모아오기를 켜고 전체 접근을 허용하면 쏙을 열 때 설정 이후 사진 앱에 저장한 새 스크린샷을 찾습니다.",
       "‘쏙 바로 담기’는 이용자가 실행하면 단축어에서 찍은 화면 한 장을 쏙에 전달합니다. 처음 실행할 때 이미지 전달 여부를 선택할 수 있습니다. 이 방법에는 사진 보관함 전체 접근과 알림 권한이 필요하지 않습니다.",
       "사진 추가: 이용자가 내보내기를 고른 기록 사진을 사진 앱에 저장하기 위해",
       "카메라: 앱 안에서 기록 사진을 찍기 위해",
       "마이크·음성 인식: 이용자가 요리 모드에서 음성 명령을 켰을 때만 짧은 명령을 알아듣기 위해",
       "알림을 허용하면 날짜 확인과 기한 알림, 직접 고른 다시 보기 알림, 요리 타이머, 첫 달 무료 기간 종료 안내와 선택한 새 캡처 알림을 기기에 표시합니다."],
      "iOS 27 이상에서 새 캡처 알림을 따로 켜면 단축어의 자동화가 스크린샷 저장을 쏙에 알립니다. 쏙은 전체 사진 접근 권한으로 최근 스크린샷의 식별자와 촬영 시각을 기기 안에서 대조합니다. 알림을 눌러 해당 캡처를 열도록 기기에 시간 정보와 임의의 식별값을 저장합니다. 알림에는 사진이나 사진에서 읽은 글자를 넣지 않습니다."]),
    ("6. 이용자가 직접 밖으로 보내는 경우",
     ["다음은 이용자가 직접 고를 때만 일어나며, 받는 쪽 서비스의 정책이 적용됩니다.",
      ["공유: 이용자가 고른 앱으로 사진이나 글이 전달됩니다.",
       "지도에서 열기: 장소 이름이 지도 앱(안드로이드는 이용자가 쓰는 지도 앱, 아이폰은 Apple 지도)으로 전달됩니다.",
       "백업 파일: 이용자가 고른 저장 위치에 파일이 만들어집니다. 그 위치가 클라우드라면 해당 서비스에 저장됩니다.",
       "안드로이드의 ‘개선 제안 보내기’는 기기 모델, 운영체제 버전, 앱 버전을 메일 초안에 넣습니다. 아이폰의 ‘문의·의견 보내기’는 받는 사람만 지정합니다.",
       "설정에 ‘내 사용 요약’이 있는 이전 버전에서는 ‘내 사용 요약 → 의견 메일 미리 보기’에서 받는 사람, 제목과 본문을 확인할 수 있습니다. ‘메일 작성’을 누르면 쏙이 메일 앱에 초안을 전달합니다. 본문에는 최근 28일의 항목별 합계만 들어가며 개별 날짜나 기기 정보는 넣지 않습니다.",
       "메일 앱에서 내용을 고치거나 보내지 않고 닫을 수 있습니다. 개발자는 이용자가 직접 보낸 메일의 발신 주소와 내용을 받아 답장에만 쓰며, 답장에 더 이상 필요하지 않거나 삭제를 요청하면 지웁니다."]]),
    ("7. 인터넷 연결",
     ["### 안드로이드",
      "앱에는 인터넷 접근 권한이 없습니다. 쏙 프로 결제와 이용권 확인은 휴대폰에 설치된 Google Play 스토어 앱을 통해 이루어집니다.",
      "### 아이폰",
      "앱은 개발자의 서버와 통신하지 않습니다. 다만 다음 경우에는 Apple이 제공하는 기능이 Apple 서버에 연결될 수 있으며, Apple의 개인정보 처리방침이 적용됩니다.",
      ["구매·구독과 이용권 확인(StoreKit)",
       "이용자가 단축어 추가를 선택할 때 Apple의 iCloud 공유 링크로 단축어 불러오기",
       "iCloud 사진에만 있는 원본을 이용자가 열 때 원본 내려받기",
       "이용자가 \"지도에서 찾아보기\"를 누를 때 Apple 지도"]]),
    ("8. 구매",
     ["\"쏙 프로\"는 안드로이드에서는 Google Play, 아이폰에서는 App Store 결제로 구매합니다. "
      "결제 수단 등 결제 정보는 Google 또는 Apple이 처리하며 개발자에게 전달되지 않습니다. "
      "앱은 스토어에서 이용권과 혜택을 확인하고 구매 승인 대기, 구독 갱신 상태, 무료 기간 종료 시각 등 이용권 관리에 필요한 정보를 기기에 저장합니다. 개발자는 구매자의 이름이나 메일 주소를 받지 않습니다.",
      "안드로이드에서는 지역별 안내를 위해 Google Play 결제 국가 코드를 기기에 저장할 수 있습니다. 구매 확인을 마치지 못하면 재시도를 위해 구매 토큰을 기기에 보관하고, 확인이 끝나거나 보유하지 않은 구매로 확인되면 지웁니다. 이전 버전에서도 이 정보는 ‘내 사용 요약’이나 요약 메일에 들어가지 않습니다."]),
    ("9. 기기 백업",
     ["### 안드로이드",
      "이전 버전의 ‘내 사용 요약’ 기록과 기록 설정은 안드로이드 기본 백업, 기기 간 이전, 쏙에서 직접 만드는 백업 파일에 포함되지 않습니다.",
      "안드로이드 기본 백업과 기기 간 이전에는 이미 사용한 무료 횟수와 첫 정리 대상의 기준 시각을 담는 파일만 포함하도록 설정했습니다. Google 계정 백업 설정에 따라 이 파일이 Google에 저장될 수 있으며 개발자는 접근할 수 없습니다. 사진, 분류 기록과 사진에서 읽은 글자는 이 파일에 들어가지 않습니다.",
      "분류 기록과 폴더, 쏙에서 찍은 사진을 옮기려면 쏙에서 백업 파일을 만드세요. 이 파일에도 이미 사용한 무료 횟수와 첫 정리 기준 시각이 들어갑니다. 갤러리의 원본은 따로 옮겨야 합니다.",
      "### 아이폰",
      "이전 버전의 ‘내 사용 요약’ 기록과 기록 설정은 기기 백업에서 제외하도록 설정했으며, 쏙에서 직접 만든 백업 파일에도 넣지 않습니다.",
      "쏙에서 직접 만든 백업 파일에는 앱 전용 사진과 사본, 이미 사용한 무료 횟수, 첫 정리의 기준 시각과 완료 여부가 포함됩니다. 사진 보관함의 참조로 연결한 사진 원본은 별도로 옮겨야 합니다.",
      "앱 데이터는 이용자의 iCloud 백업이나 컴퓨터 백업에 포함될 수 있습니다. 이 백업은 이용자의 Apple 계정과 백업 설정에 따라 Apple 또는 이용자의 컴퓨터에 저장되며, 개발자는 접근할 수 없습니다."]),
    ("10. 보관과 삭제",
     [["앱을 삭제하면 앱 전용 공간의 기록, 앱에서 찍은 사진, 앱이 보관하던 사본이 모두 함께 지워집니다. 아이폰에서는 이미 만들어진 iCloud·컴퓨터 백업에 그 백업의 보관 기간 동안 남을 수 있습니다.",
       "앱 안에서 ‘쏙에서만 빼기’를 고르면 쏙에 저장된 기록과 해당 사본을 지웁니다. 갤러리나 사진 앱에 원본이 있으면 그대로 둡니다. ‘쏙 바로 담기’로 찍은 화면은 쏙에만 있을 수 있으니 삭제 전에 필요한 사진을 따로 보관하세요.",
       "원본까지 지우기를 고르면, 안드로이드는 휴대폰 휴지통으로, 아이폰은 시스템 확인을 거쳐 사진 앱의 \"최근 삭제된 항목\"으로 옮겨집니다. 보통 30일 뒤 완전히 지워집니다.",
       "갤러리·사진 앱의 원본은 앱을 삭제해도 남습니다.",
       "‘내 사용 요약’이 없는 새 버전으로 업데이트한 뒤 앱을 열면 앱이 기기에 남은 요약용 횟수와 기록 설정의 삭제를 시도합니다. 사진, 분류 기록, 무료 횟수와 이용권, 메일 앱의 초안이나 이미 보낸 메일에는 영향을 주지 않습니다.",
       "이전 버전의 ‘설정 → 내 사용 요약’에서 ‘사용 횟수 기록하기’를 끄면 새로 기록하지 않습니다. 기존 기록은 남습니다. 앱이 다음에 사용 기록을 읽거나 갱신할 때 최근 28일을 벗어난 기록을 정리합니다. 앱을 쓰지 않으면 그때까지 기기에 남을 수 있습니다.",
       "이전 버전에서 ‘사용 기록 지우기’를 확인하면 기기에 저장된 사용 요약의 횟수를 모두 지웁니다. 기록 설정, 사진, 폴더, 남은 무료 횟수와 이용권은 그대로입니다. 메일 앱에 넘긴 초안이나 이미 보낸 메일에는 영향이 없습니다.",
       "개발자에게 보낸 메일은 삭제를 요청하면 지웁니다."]]),
    ("11. 아동의 개인정보",
     ["앱은 만 14세 미만 아동을 대상으로 하지 않습니다. 앱은 연령과 관계없이 사용 기록을 개발자에게 자동으로 보내지 않습니다."]),
    ("12. 문의",
     [f"개인정보 처리에 관한 문의는 플래너피규어(Planar Figure) {CONTACT} 로 보내 주세요."]),
    ("13. 방침 변경",
     ["내용이 바뀌면 이 페이지의 시행일을 갱신하고, 중요한 변경은 앱 업데이트 안내에 함께 적습니다."]),
]

PRIVACY_EN = [
    ("1. Summary",
     ["ssok (the \"App\") organizes screenshots and photo notes you will use later, on your phone. "
      "This policy covers both the Android (Google Play) and iPhone (App Store) apps.",
      ["ssok works without a developer server, sign-up, login or ads.",
       "New versions of ssok on Android and iPhone no longer record daily counts for My activity.",
       "The App does not automatically send photos or activity to the developer."],
      "Where the platforms differ, such as permissions, internet access and backups, Android and iPhone are described separately below."]),
    ("2. Information collected by the developer",
     ["The App does not automatically send information to the developer. If you send an email, the developer receives your email address and the contents of the message you send. Section 6 explains what the App puts in each draft."]),
    ("3. What the App stores on your device",
     ["ssok manages your photos and filing records in its private storage on your device. Section 9 explains backups and device transfers.",
      "On Android and iPhone, you can practice filing and finding a sample coupon or recipe without giving ssok access to your photos. The sample stays out of your library. Trying it does not start a subscription or use a free save.",
      ["Filing records: which photo went to which folder, dates and place names you set, and whether an item is finished",
       "Text read from photos: part of the text recognized on the device, used for search and for date and place-name suggestions",
       "Photos taken in the App: photo notes taken with the in-app camera (not saved to your gallery or Photos library)",
       "Settings: folder names and order, reminder timing, display language and so on"],
      "### Versions with the first-save tip and Weekend reminders",
      "The first-save tip uses a saved photo and its folder on your device to help you find it again. It disappears when you open the photo or dismiss the tip.",
      "Weekend reminders are off by default. If enabled, the App checks filing times, folders, dates and scheduled reminders on the device. It uses the previous and pending notification times to avoid repeats. If you recently opened a saved recipe or place, it keeps a single local cutoff for pausing automatic reminders. It does not keep a list of views or send this information to a server. Alerts exclude photos and titles. You can turn off the feature at any time in Settings.",
      "### Earlier versions with My activity in Settings",
      "In Settings → My activity you can see totals and daily counts for the last 28 days, including today, based on the date on your device. Recording is on by default.",
      ["The App counts the days you opened ssok, the days you used it with full photo access and the days you reopened a sample in its folder.",
       "It counts captures filed for the first time and reminders set. Captures from your first cleanup count here even though they use no free saves. It also counts how often you reopened a filed capture and how many of those times you opened one filed on an earlier day.",
       "It separately counts days you needed more free saves, viewed Pro plans or tried to purchase Pro. Tapping a purchase button can count as an attempt even if the payment screen does not open or you cancel."],
      "My activity records only dates and counts by category. It leaves out photos, text read from photos, file paths, exact times, user or device identifiers, purchase outcomes and amounts.",
      "### Android",
      "When you file a screenshot from your gallery, ssok records where to find it and which folder you chose. The original stays in your gallery. Filing it creates no new folder or copy in your file manager.",
      "### iPhone",
      ["ssok stores a Photos library reference (identifier) for screenshots it collects from Photos. When you pick photos in the App, ssok uses a reference if it can link to the original and keeps a private copy otherwise.",
       "ssok stores private copies of images you send through the share sheet or Shortcuts. The quick save shortcut and the in-app camera save images in ssok only.",
       "The App, the ssok share extension and the widgets use a shared storage area on the device (App Group) so they see the same records. Section 9 explains how device backups work."]]),
    ("4. Processed on the device only",
     [["Text and barcode recognition runs on the device (an on-device model on Android, Apple Vision on iPhone).",
       "Dates and place names read from photos are suggestions. A local notification may ask you to check a suggested coupon date as it approaches. Expiry reminders use the date you confirm.",
       "Read-aloud (cooking mode) uses the speech voices installed on your device.",
       "Voice commands (cooking mode) use on-device speech recognition only. If your device does not support it, voice commands stay off.",
       "Notifications are scheduled locally on the device. There is no push server."]]),
    ("5. Permissions and why",
     ["You can turn permissions off at any time in your phone settings. Only the related feature stops.",
      "### Android",
      ["Photos: to detect new screenshots and show the photos you saved",
       "Notifications for folder selection after a screenshot, date checks, expiry reminders, one-time reminders you choose and detection status",
       "Display over other apps (optional): to show folder buttons in a corner right after a capture",
       "Camera: to take photo notes inside the App",
       "Microphone: to understand short voice commands such as \"next\" or \"again\" in cooking mode",
       "Exact alarms and reminders (optional): to notify you when a cooking timer you set finishes, including while outside the App. You can enable or disable this access in your phone settings. Notifications may be restricted by notification permissions or device settings.",
       "Media management: to move photos you chose to delete from the gallery into your phone's trash",
       "Also: vibration, restarting detection after reboot, keeping detection running, checking network status (this is not internet access), Google Play billing"],
      "### iPhone",
      ["ssok uses Photos access to display library images and add photos you select. With limited access, ssok can access only the library photos you choose. With full access, the App finds existing screenshots for the first cleanup. If you enable collection and allow full access, ssok looks for new screenshots saved to Photos since setup when you open the App.",
       "When you run the quick save shortcut, Shortcuts takes a screenshot and passes that image to ssok. You can decide whether to allow the transfer on first use. This method needs neither full Photos access nor notification permission.",
       "Add to Photos: to save record photos you choose to export to your Photos library",
       "Camera: to take photo notes inside the App",
       "Microphone and speech recognition: only when you turn on voice commands in cooking mode",
       "If allowed, notifications show date checks, expiry reminders, one-time reminders you choose, cooking timers, reminders before a free month ends and optional screenshot alerts on your device."],
      "On iOS 27 or later, if you enable screenshot alerts, a Shortcuts automation tells ssok when you save a screenshot. With full Photos access, ssok checks recent screenshot identifiers and capture times on your device. It stores timing information and a random identifier locally to open the relevant screenshots when you tap the alert. The alert contains no images or text read from them."]),
    ("6. When you send something out yourself",
     ["These happen only when you choose them, and the receiving service's policy applies.",
      ["Share: photos or text go to the app you pick.",
       "Open in Maps: the place name goes to a map app (your map app on Android, Apple Maps on iPhone).",
       "Backup file: a file is created at the location you pick. If that location is a cloud service, the file is stored there.",
       "On Android, Send feedback adds your device model, OS version and app version to the draft. On iPhone, Contact and feedback sets only the recipient.",
       "In earlier versions with My activity in Settings, go to My activity → Preview feedback email to review the recipient, subject and message. Tap Write email to pass the draft to your email app. The body contains only totals by category for the last 28 days. It leaves out individual dates and device details.",
       "You can edit the draft in your email app or close it without sending. If you send it, the developer receives your email address and message, uses them only to reply and deletes them when no longer needed for the reply or on request."]]),
    ("7. Internet access",
     ["### Android",
      "The App has no internet permission. ssok Pro purchases and access checks go through the Google Play Store app on your phone.",
      "### iPhone",
      "The App does not communicate with any developer server. Apple's own frameworks may connect to Apple in the following cases, and Apple's privacy policy applies:",
      ["Purchases, subscriptions and access checks (StoreKit)",
       "Opening a preconfigured shortcut via an Apple iCloud link when you choose to add it",
       "Downloading an original that is stored only in iCloud Photos, when you open it",
       "Apple Maps, when you tap \"Find on Maps\""]]),
    ("8. Purchases",
     ["\"ssok Pro\" is purchased through Google Play on Android and through the App Store on iPhone. "
      "Payment details are handled by Google or Apple and are not shared with the developer. "
      "The App checks your access and offer eligibility with the store. On your device it stores details needed to manage access, such as pending approvals, renewal status and the end of a free trial. The developer does not receive the buyer's name or email address.",
      "On Android, ssok may store the Google Play billing country code on your device to show information for your region. If a purchase still needs confirmation, the App keeps its purchase token on the device to retry. It removes the token when Google Play confirms the purchase or reports that you no longer own it. Earlier versions exclude these details from My activity and its email draft."]),
    ("9. Device backups",
     ["### Android",
      "My activity counts and the recording setting from earlier versions are excluded from Android backups, device-to-device transfers and backup files you create in ssok.",
      "For Android backups and device transfers, ssok includes only the file for the free-use count and the cutoff time for the first cleanup batch. Depending on your Google Account backup settings, Google may store this file. The developer cannot access it. The file contains no photos, filing records or text read from photos.",
      "To move filing records, folders and photos taken in ssok, create a backup file in the App. It also includes the free-use count and first cleanup cutoff time. Move the originals in your gallery separately.",
      "### iPhone",
      "Earlier versions with My activity mark the counts and recording setting for exclusion from device backups and omit both from backup files created in the App.",
      "A backup file you create in ssok includes private photos and copies stored in the App, the number of free saves used, the first cleanup cutoff time and whether you finished that cleanup. Transfer originals linked from your Photos library separately.",
      "App data may be included in your own iCloud or computer backup. That backup is stored by Apple or on your computer according to your Apple Account and backup settings, and the developer cannot access it."]),
    ("10. Retention and deletion",
     [["Deleting the App deletes its records, photos taken in the App and copies it kept. On iPhone, they may remain in iCloud or computer backups made earlier, for as long as those backups are kept.",
       "“Remove from ssok only” removes the record and its private copy from ssok. If an original exists in your gallery or Photos library, it stays there. A screenshot taken with the quick save shortcut may exist only in ssok. Save a separate copy before deleting it if you want to keep it.",
       "If you choose to delete the original too, it moves to your phone's trash on Android, or, after the system's confirmation, to \"Recently Deleted\" in Photos on iPhone. It is usually removed for good after 30 days.",
       "Originals in your gallery or Photos library remain when you delete the App.",
       "When you open the App after updating to a version without My activity, it tries to delete the previous daily counts and recording setting from your device. This does not affect your photos, filing records, free saves, Pro access, email drafts or sent messages.",
       "In earlier versions with My activity, turn off Keep daily counts in Settings → My activity to stop recording. Existing counts remain. The App removes entries outside the last 28 days when it next loads or updates activity. If you stop using the App, old entries may remain on the device until then.",
       "In those versions, confirm Clear activity to delete all saved activity counts on this device. This leaves the recording setting, photos, folders, remaining free saves and Pro access unchanged. It does not remove drafts passed to your email app or messages already sent.",
       "You can ask the developer to delete emails you have sent."]]),
    ("11. Children",
     ["The App is not directed to children under 14. It does not automatically send anyone’s activity to the developer."]),
    ("12. Contact",
     [f"Questions about privacy: Planar Figure, {CONTACT}"]),
    ("13. Changes",
     ["If this policy changes, the effective date on this page is updated. Important changes are also noted in app update notes."]),
]

# ── 이용약관 ─────────────────────────────────────────────────────────

TERMS_KO = [
    ("1. 목적",
     ["이 약관은 플래너피규어(Planar Figure, 이하 \"개발자\")가 제공하는 쏙(이하 \"앱\")의 안드로이드판과 아이폰판을 이용하는 데 필요한 사항을 정합니다. "
      "앱을 설치해 사용하면 이 약관에 동의한 것으로 봅니다."]),
    ("2. 서비스 내용",
     ["앱은 이용자의 기기 안에서 스크린샷을 폴더로 정리하고, 날짜 알림·검색·요리 모드·사진 기록·위젯·백업 파일 같은 기능을 제공하는 도구입니다. "
      "별도 서버나 계정 없이 기기 안에서 동작합니다."]),
    ("3. 쏙 프로와 계속 쓸 수 있는 기능",
     [["안드로이드와 아이폰에서 사진 접근 권한이나 결제 없이 예시 쿠폰이나 레시피를 폴더에 담고 다시 찾아볼 수 있습니다. 예시는 실제 보관함에 저장되지 않습니다. 예시를 사용해도 구독이나 첫 달 무료 혜택이 시작되지 않고, 알림이 예약되거나 무료 횟수가 차감되지 않습니다.",
       "안드로이드 1.0.6 이상과 아이폰에서는 사진 전체 접근을 허용한 뒤 처음 찾은 기존 스크린샷을 정리를 끝낼 때까지 무료로 담고 정리할 수 있습니다. 이 첫 목록의 저장은 무료 횟수에서 차감하지 않으며, 이후 새로 생긴 사진은 첫 목록에 추가되지 않습니다.",
       "안드로이드와 아이폰에서 새 캡처를 미분류에 모으는 기능은 무료입니다. 쏙 프로 이용권이나 남은 무료 횟수가 없어도 쓸 수 있습니다.",
       "안드로이드 1.0.8 이상과 아이폰에서는 새 캡처나 사진을 처음 폴더에 담는 횟수와 새 촬영 기록을 시작하는 횟수를 합쳐 총 20회까지 무료입니다. 저장에 성공한 사진 한 장이나 새 기록 한 건당 1회씩 차감합니다. 폴더 사이 옮기기·이미 담은 항목의 재분류는 차감하지 않으며, 담은 것을 지우거나 되돌려도 사용 횟수는 되돌아가지 않습니다.",
       "무료 20회를 모두 쓰면 첫 정리 대상 외의 새 캡처나 사진을 폴더에 담거나 새 촬영 기록을 시작할 때 쏙 프로 이용권이 필요합니다.",
       "이용권이 없어도 이미 담은 것을 열고, 꺼내 쓰고, 끝내고, 삭제할 수 있습니다. 날짜 알림, 요리 모드, 폴더 만들기, 이미 시작한 기록에 사진 추가하기도 계속 쓸 수 있습니다.",
       "쏙 프로는 월 구독과 평생 구매 두 가지이며, 제공하는 기능은 같습니다. Google Play 안드로이드판의 한국 기준 월 구독은 월 1,000원, 평생 구매는 15,000원입니다. 해외 안드로이드 월 요금도 1,000원을 기준으로 환산·인하했습니다. 아이폰판 및 다른 국가의 통화·세금·최종 가격은 각 스토어의 구매 화면에서 확인해 주세요.",
       "앱 자체에서 따로 운영하는 무료 체험 기간은 없습니다."]]),
    ("4. 월 구독: 첫 달 무료와 자동 갱신",
     [["월 구독을 처음 시작할 때 스토어가 해당 계정에 첫 달 무료 혜택을 제공하고 이용자가 구매 화면에서 월 구독을 직접 승인한 경우에만 무료 1개월이 시작됩니다. 첫 달 무료는 스토어 계정당 한 번이며, 대상 여부는 각 스토어가 정합니다"
       "(Google Play의 무료 체험, App Store의 첫 구독 혜택).",
       "무료 기간 이후의 유료 전환은 각 스토어의 동의 절차와 구매 화면에 표시된 조건에 따릅니다. 한국 Google Play는 유료 전환 전에 동의를 요청하며, 기한 내 동의하지 않으면 구독을 취소합니다. 유료 구독은 해지하지 않는 한 매월 자동 갱신되며 요금이 청구됩니다.",
       "Google Play: 무료 체험이 끝나기 전에 해지하면 요금이 청구되지 않습니다. 해지는 Google Play 앱 → 프로필 → 결제 및 정기 결제 → 정기 결제에서 할 수 있습니다.",
       "App Store: 무료 기간을 포함해 현재 기간이 끝나기 최소 24시간 전에 해지하지 않으면 자동으로 갱신되며, 기간이 끝나기 전 24시간 안에 다음 기간 요금이 Apple 계정으로 청구됩니다. "
       "해지는 설정 → Apple 계정 → 구독에서 할 수 있습니다.",
       "해지해도 이미 결제한 기간(또는 남은 무료 기간)이 끝날 때까지 이용할 수 있고, 그 뒤로는 갱신되지 않습니다. 앱 삭제만으로는 구독이 해지되지 않습니다.",
       "안드로이드판은 월 구독 이용권을 정기적으로 Google Play에서 확인합니다. 마지막으로 이용권을 확인한 뒤 최대 3일 동안 오프라인에서도 새로 담을 수 있습니다. 이 기간 안에 다시 확인하지 못하면 새로 담기가 일시 중단되며, 인터넷에 연결해 구매 내역을 다시 확인하면 이용권 상태에 따라 재개됩니다. 기존 자료 열람·사용·정리·삭제는 계속할 수 있습니다. 실제 이용 가능 기간은 스토어가 확인한 구독 상태에 따릅니다.",
       "구독 가격이 바뀌면 각 스토어의 절차에 따라 미리 알립니다."]]),
    ("5. 평생 구매",
     [["평생 구매는 한 번만 결제하며 자동 갱신이나 정기 청구가 없습니다.",
       "월 구독을 쓰다가 평생 구매로 바꾸려면 월 구독을 따로 해지해 주세요. 월 구독은 평생 구매로 자동 전환되거나 남은 기간이 환불되지 않습니다."]]),
    ("6. 구매 복원과 플랫폼",
     [["구매는 구매에 쓴 Google 계정 또는 Apple 계정에 기록됩니다. 같은 계정으로 다시 설치하면 안드로이드는 \"구매 내역 다시 불러오기\", 아이폰은 \"구매 복원\"으로 되살릴 수 있습니다.",
       "안드로이드(Google Play)에서 구매한 이용권은 아이폰에서 쓸 수 없고, 아이폰(App Store)에서 구매한 이용권도 안드로이드에서 쓸 수 없습니다."]]),
    ("7. 결제와 환불",
     ["결제는 Google 또는 Apple이 처리하며, 환불은 각 스토어의 정책과 절차를 따릅니다. 개발자는 결제를 직접 처리하지 않아 환불을 대신 승인할 수 없습니다.",
      [f"Google Play: Google Play 환불 정책에 따라 요청할 수 있습니다. {PLAY_REFUND_KO}",
       f"App Store: Apple의 문제 신고 페이지에서 요청할 수 있습니다. {APPLE_REFUND}"],
      "관련 법령이 보장하는 이용자의 청약 철회 등 권리는 이 약관으로 제한되지 않습니다."]),
    ("8. 아이폰판과 Apple 표준 사용권 계약",
     [f"App Store에서 받은 앱에는 이 약관과 함께 Apple의 표준 최종 사용자 사용권 계약(EULA)이 적용됩니다. {APPLE_EULA}"]),
    ("9. 인식 결과와 알림의 한계",
     ["사진에서 읽은 날짜·장소 이름·재료와 조리 순서는 자동 인식이라 틀릴 수 있으며, 개발자는 그 정확성을 보장하지 않습니다. "
      "사진에서 읽은 날짜는 후보입니다. 쿠폰의 날짜 후보가 가까워지면 날짜가 맞는지 물을 수 있습니다. 기한 알림에는 이용자가 확인한 날짜를 씁니다. 쿠폰 만료일이나 예약 날짜 같은 중요한 정보는 원본에서 직접 확인해 주세요. "
      "이와 별도로 ‘나중에 알려 주기’에서 시간을 고르면 기기에 일회성 알림을 예약해 선택한 시각에 해당 캡처를 다시 볼 수 있게 합니다. "
      "알림은 기기의 절전·알림 설정에 따라 늦거나 오지 않을 수 있습니다."]),
    ("10. 사진 기록의 성격",
     ["앱에서 찍은 사진에 표시되는 시각과 기록은 이용자의 기억을 돕기 위한 것이며, 법적 증거로서의 효력을 보장하지 않습니다."]),
    ("11. 이용자의 책임",
     [["원본까지 지우기를 고르면 안드로이드는 휴대폰 휴지통으로, 아이폰은 사진 앱의 \"최근 삭제된 항목\"으로 옮겨집니다. 그곳에서도 지워지면 되살릴 수 없습니다.",
       "앱에서 찍은 사진은 앱 전용 공간에 있어 앱을 삭제하면 함께 지워집니다. 남겨야 할 것은 미리 공유하거나 백업 파일로 내보내 주세요.",
       "휴대폰을 바꿀 때는 앱 설정에서 백업 파일을 만들어 새 휴대폰에서 가져와 주세요."]]),
    ("12. 보증의 부인과 책임의 제한",
     ["앱은 제공되는 상태 그대로 제공됩니다. 법령이 허용하는 범위에서, 앱 이용 중 생긴 데이터 손실이나 인식·알림 오류로 인한 손해에 대해 개발자는 책임을 지지 않습니다. "
      "다만 개발자의 고의 또는 중대한 과실로 생긴 손해는 예외입니다."]),
    ("13. 서비스 변경",
     ["기능은 앱 업데이트로 바뀔 수 있습니다. 이미 구매한 평생 구매의 혜택(새로 담기)은 줄이지 않습니다."]),
    ("14. 문의",
     [f"약관에 관한 문의는 {CONTACT} 로 보내 주세요."]),
]

TERMS_EN = [
    ("1. Purpose",
     ["These terms govern your use of ssok (the \"App\") for Android and iPhone, provided by Planar Figure (the \"developer\"). "
      "By installing and using the App you agree to them."]),
    ("2. The service",
     ["The App organizes screenshots into folders on your device and offers date reminders, search, cooking mode, photo notes, widgets and backup files. "
      "It works on your device, with no server and no account."]),
    ("3. ssok Pro and what stays available",
     [["On Android and iPhone, you can file and find a sample coupon or recipe without granting photo access or making a purchase. The sample stays out of your library. Trying it does not start a subscription or a free month, schedule a reminder, or use a free save.",
       "On Android (from version 1.0.6) and iPhone (from launch), the existing screenshots found on the first scan after full photo access is granted can be saved and organized for free until that batch is finished. Saving this initial batch does not use the free-save allowance. Screenshots created later are not added to that batch.",
       "On Android and iPhone, collecting new screenshots in Unsorted is free even if you have no free saves left and no ssok Pro access.",
       "On Android (from version 1.0.8) and iPhone (from launch), you have 20 free saves in total for filing new screenshots or photos for the first time and starting new photo records. Each successfully filed image or newly saved record uses one free save. Moving items between folders or reorganizing saved items does not use one, and deleting or undoing does not restore the allowance.",
       "After those 20 free saves, you need ssok Pro to file new images outside the first cleanup batch or start new photo records.",
       "Without ssok Pro, you can still open, use, finish and delete what you already saved. Date reminders, cooking mode, making folders and adding photos to a record you already started also keep working.",
       "ssok Pro comes as a monthly subscription or a lifetime purchase with the same features. For Android on Google Play in South Korea, the monthly subscription is KRW 1,000 per month and the lifetime purchase is KRW 15,000. Android monthly prices in other countries have also been reduced using KRW 1,000 as the conversion basis. Check the relevant store purchase screen for iPhone prices, local currency, taxes and the final amount.",
       "The App does not run a separate trial period of its own."]]),
    ("4. Monthly subscription: free first month and auto-renewal",
     [["When you first subscribe, the free month starts only if the store offers it to your account and you confirm the monthly subscription on the store’s purchase screen. The free month is available once per store account, and eligibility is decided by the store "
       "(a Google Play free trial or an App Store introductory offer).",
       "Conversion after the free month follows the store's consent process and the conditions shown at purchase. In South Korea, Google Play requests consent before paid conversion and cancels the subscription if consent is not provided by the deadline. Paid subscriptions renew automatically every month unless you cancel.",
       "Google Play: cancel before the free trial ends and you will not be charged. Cancel in the Google Play app → profile → Payments & subscriptions → Subscriptions.",
       "App Store: the subscription renews automatically unless cancelled at least 24 hours before the end of the current period, including the free month. "
       "Your Apple Account is charged for the next period within 24 hours before the current period ends. Cancel in Settings → Apple Account → Subscriptions.",
       "After cancelling, access continues until the end of the paid period (or the remaining free month), with no further renewal. Deleting the App does not cancel a subscription.",
       "On Android, the App periodically checks your monthly subscription with Google Play. You can keep adding items offline for up to three days after the last successful verification. If the subscription cannot be verified within that time, adding new items pauses until you reconnect and refresh your purchases, subject to your subscription status. You can still open, use, organize and delete existing items. Access remains subject to the subscription status verified by the store.",
       "If the subscription price changes, you will be notified in advance according to each store's process."]]),
    ("5. Lifetime purchase",
     [["The lifetime purchase is a one-time payment with no automatic renewal or recurring charges.",
       "To switch from monthly to lifetime, cancel the monthly subscription separately. It is not converted into the lifetime purchase, and the remaining period is not refunded automatically."]]),
    ("6. Restoring purchases and platforms",
     [["Purchases are tied to the Google account or Apple Account used to buy them. Reinstall with the same account and use \"Restore purchase\" (Android) or \"Restore purchases\" (iPhone).",
       "Access bought on Android (Google Play) cannot be used on iPhone, and access bought on iPhone (App Store) cannot be used on Android."]]),
    ("7. Payments and refunds",
     ["Payments are processed by Google or Apple, and refunds follow each store's policies and procedures. The developer does not process payments and cannot grant refunds on the store's behalf.",
      [f"Google Play: request a refund under Google Play's refund policy. {PLAY_REFUND_EN}",
       f"App Store: request a refund on Apple's Report a Problem page. {APPLE_REFUND}"],
      "Nothing in these terms limits any right you have under applicable consumer law, such as a right of withdrawal."]),
    ("8. iPhone version and Apple's standard EULA",
     [f"For the App obtained from the App Store, Apple's Licensed Application End User License Agreement (standard EULA) applies in addition to these terms. {APPLE_EULA}"]),
    ("9. Limits of recognition and reminders",
     ["Dates, place names, ingredients and recipe steps read from photos are recognized automatically and can be wrong. The developer does not warrant their accuracy. "
      "Dates read from photos are suggestions. The App may ask you to check a suggested coupon date as it approaches. Expiry reminders use the date you confirm. Please check important details such as coupon expiry or booking dates in the original. "
      "Separately, when you choose a time in ‘Remind me later’, the App schedules a one-time reminder on your device to revisit that screenshot. "
      "Reminders may be late or missing depending on your device's battery and notification settings."]),
    ("10. Nature of photo notes",
     ["Times and notes shown on photos taken in the App are there to help you remember. They are not guaranteed to have any legal effect as evidence."]),
    ("11. Your responsibilities",
     [["If you choose to delete an original, it moves to your phone's trash on Android, or to \"Recently Deleted\" in Photos on iPhone. Once removed from there, it cannot be restored.",
       "Photos taken in the App live in its private storage and are deleted when the App is deleted. Share or export a backup file first if you need to keep them.",
       "When changing phones, create a backup file in the App's settings and import it on the new phone."]]),
    ("12. Disclaimer and limitation of liability",
     ["The App is provided \"as is\". To the extent permitted by law, the developer is not liable for data loss or for damage caused by recognition or reminder errors, "
      "except where caused by the developer's intent or gross negligence."]),
    ("13. Changes",
     ["Features may change through app updates. The benefit of a lifetime purchase already made (adding new items) will not be reduced."]),
    ("14. Contact",
     [f"Questions about these terms: {CONTACT}"]),
]

# ── 고객 지원 ────────────────────────────────────────────────────────

SUPPORT_KO = [
    ("저장한 사진을 다시 찾으려면",
     ["첫 사진을 폴더에 담은 뒤 ‘저장한 사진 보기’를 누르세요. 사진을 닫으면 저장한 폴더가 보여요. 다시 열어도 무료 횟수가 줄지 않아요.",
      "설정에서 ‘주말에 다시 보기’를 켜면 토요일 오전 10시쯤 최근 1~28일 사이에 저장한 레시피나 장소를 최대 한 번 추천해요. 추천할 사진이 없거나 토요일 오전 10시까지 72시간이 채 남지 않았을 때 레시피나 장소를 다시 봤다면 그 주에는 보내지 않아요. 직접 설정한 알림은 그대로예요."]),
    ("문의하기",
     [f"사용 중 궁금한 점, 오류, 개선 제안은 {CONTACT} 로 보내 주세요. 쓰고 있는 휴대폰 기종과 운영체제 버전, 앱 버전을 함께 적어 주시면 더 빨리 도와드릴 수 있어요. "
      "쏙 설정의 ‘개선 제안 보내기’로도 메일을 쓸 수 있어요."]),
    ("결제 전에 써 볼 수 있나요?",
     ["첫 화면에서 ‘권한 없이 예시로 해보기’ 또는 ‘예시로 해보기’를 누르세요.",
      "예시 쿠폰이나 레시피를 고르고 폴더에 담은 뒤, 그 폴더를 열어 다시 찾아보세요. 사진 접근 권한이나 구독 신청은 필요 없어요.",
      "예시는 실제 보관함에 남지 않아요. 알림이 설정되거나 구독이 시작되지 않고, 무료 횟수도 줄어들지 않아요."]),
    ("안드로이드에서 스크린샷은 어떻게 담나요?",
     [["설정에서 스크린샷 감지를 켜 두면, 캡처하는 순간 화면 구석의 폴더 버튼이나 알림에서 폴더를 고를 수 있어요(폴더 버튼은 \"다른 앱 위에 표시\"를 허용했을 때 떠요).",
       "고르지 않고 넘긴 캡처는 미분류에 모여 있어 나중에 정리할 수 있어요.",
       "예전에 찍어 둔 스크린샷은 갤러리에서 공유 → \"쏙에 담기\"로 넣을 수 있어요."]]),
    ("아이폰에서 버튼으로 바로 담으려면요?",
     ["단축어로 화면을 찍으면 바로 폴더를 고를 수 있어요. ‘나중에 정리’를 누르면 미분류에 무료로 담겨요. 사진 접근이나 알림 권한은 필요 없어요.",
      ["첫 화면의 ‘바로 담기 단축어 추가’ 또는 쏙 설정 → ‘버튼으로 바로 담기’에서 안내를 열어요. 안내에 따라 단축어 앱에서 추가를 확인하세요.",
       "단축어 앱의 갤러리만 열린다면 쏙으로 돌아와 ‘단축어 추가 화면 다시 열기’를 누르세요. 다음 두 방법 중 기기에서 지원하는 한 가지만 연결하면 돼요.",
       "동작 버튼이 있는 아이폰은 설정 → 동작 버튼 → 단축어 → 단축어 선택에서 ‘쏙 바로 담기’를 고르세요.",
       "뒷면 탭을 쓰려면 설정 → 손쉬운 사용 → 터치 → 뒷면 탭에서 두 번 탭 또는 세 번 탭을 고르고 ‘쏙 바로 담기’를 선택하세요.",
       "처음 실행할 때 쏙에 이미지를 전달할 수 있도록 허용해 주세요. 직접 만든 단축어에서 ‘폴더’를 미리 지정하면 매번 묻지 않고 그 폴더에 저장해요."],
      "이렇게 찍은 화면은 쏙에만 저장돼요. 쏙에서 지우기 전에 따로 보관하고 싶다면 먼저 공유하거나 백업하세요."]),
    ("아이폰에서 평소처럼 스크린샷을 찍어도 되나요?",
     ["스크린샷 미리보기나 사진 앱에서 공유 → ssok을 누르거나 쏙에서 사진을 골라 담으세요. 새 스크린샷을 모으려면 쏙 설정 → ‘새 스크린샷 모으기’에서 사진 전체 접근을 허용하세요. 이후 사진 앱에 저장한 새 캡처는 쏙을 열 때 모아 줘요.",
      "iOS 27 이상에서 캡처 알림도 받으려면 같은 화면에서 알림을 허용하세요. ‘캡처 알림 단축어 추가’를 눌러 단축어를 추가하세요. ‘ssok에서 새 캡처 확인’ 카드의 이름 → 편집 → 저장 조건 옆의 파란 화살표를 눌러 ‘자동화’를 켜세요. 알림을 누르면 폴더를 고를 수 있어요.",
      "아이폰에서는 다른 앱 위에 폴더 버튼이 뜨지 않아요. 알림까지 수십 초가 걸릴 수 있어요. 사진에 저장한 뒤 쏙을 먼저 열어도 정리할 수 있어요."]),
    ("쏙 프로 없이 쓸 수 있는 기능은요?",
     ["안드로이드와 아이폰 모두 예시 쿠폰과 레시피를 무료로 체험할 수 있어요.",
      "사진 전체 접근을 허용한 뒤 처음 찾은 기존 스크린샷은 첫 정리가 끝날 때까지 무료로 정리할 수 있어요. 중간에 나가도 ‘모아둔 것’에서 이어서 정리할 수 있어요.",
      "새 캡처가 미분류에 모이는 것은 계속 무료예요. 새 캡처나 사진을 처음 폴더에 담으면 한 장에 1회, 새 촬영 기록을 시작하면 기록당 1회씩, 합쳐서 20회 무료예요. 저장에 성공했을 때만 써요. 이미 담은 캡처를 옮기거나 다시 분류해도 차감하지 않아요. 삭제하거나 되돌려도 사용한 횟수는 돌아오지 않아요. 20회를 모두 쓰면 첫 정리 대상 외의 새 캡처나 사진을 폴더에 담거나 새 촬영 기록을 시작할 때 쏙 프로가 필요해요.",
      "이미 담은 것 열기·꺼내 쓰기·끝내기·삭제, 날짜 알림, 요리 모드, 폴더 만들기, 이미 시작한 기록에 사진 추가는 이용권이 없어도 계속 돼요. 광고는 없어요."]),
    ("첫 달 무료는 어떻게 되나요?",
     ["첫 달 무료 혜택은 스토어가 대상 계정에 제공할 때 월 구독 신청 후 사용할 수 있어요. 결제를 원하지 않으면 안드로이드는 무료 기간이 끝나기 전에, 아이폰은 끝나기 최소 24시간 전에 해지해 주세요.",
      "한국에서는 무료 체험에서 유료 구독으로 전환하려면 스토어의 동의 절차를 확인하세요. Google Play는 기한 내 동의하지 않으면 구독을 취소해요. App Store에서는 동의해야 유료로 전환돼요. 유료 구독은 해지하지 않으면 매월 자동 갱신돼요.",
      "한국 Google Play 기준 월 구독은 월 1,000원, 평생 구매는 한 번에 15,000원이에요. 두 상품의 기능은 같아요. 아이폰판과 해외의 최종 가격·혜택은 각 스토어 구매 화면에서 확인해 주세요."]),
    ("구독은 어떻게 해지하나요?",
     ["### 안드로이드",
      "Google Play 앱 → 오른쪽 위 프로필 → 결제 및 정기 결제 → 정기 결제 → 쏙 → 정기 결제 취소.",
      "### 아이폰",
      "설정 → Apple 계정(맨 위 이름) → 구독 → ssok → 구독 취소. 앱의 쏙 프로 화면에서 \"구독 관리\"를 눌러도 같은 화면이 열려요.",
      "앱을 삭제하는 것만으로는 구독이 해지되지 않아요. 해지해도 결제한 기간이 끝날 때까지는 계속 쓸 수 있어요."]),
    ("구매를 다시 불러오려면요?",
     ["구매에 쓴 스토어 계정으로 로그인한 뒤 쏙 프로 화면에서 ‘구매 복원’을 누르세요. "
      "안드로이드에서 구매한 이용권은 아이폰에서, 아이폰에서 구매한 이용권은 안드로이드에서 쓸 수 없어요."]),
    ("환불은 어디서 하나요?",
     ["결제는 Google과 Apple이 처리해서 환불도 각 스토어에서 요청해요.",
      [f"Google Play: {PLAY_REFUND_KO}",
       f"App Store: {APPLE_REFUND}"]]),
    ("새 휴대폰으로 옮기려면요?",
     ["기존 휴대폰의 쏙 설정 → ‘폰을 바꿀 때’에서 ‘백업 파일 만들기’를 누르세요. 새 휴대폰에서는 같은 곳의 ‘백업에서 가져오기’를 사용하세요. "
      "기록, 폴더, 쏙에서 찍은 사진이 함께 옮겨져요. 갤러리·사진 앱의 스크린샷 원본은 백업 파일에 들어가지 않으니 따로 옮겨 주세요. "
      "새 휴대폰에 같은 사진이 있으면 다시 이어 붙여요. 구매는 백업 파일이 아니라 스토어 계정으로 복원해요.",
      "아이폰에서는 ‘쏙 바로 담기’로 찍은 화면 등 쏙에 따로 저장된 사본도 백업 파일에 들어가요."]),
    ("날짜를 왜 확인하라고 하나요?",
     ["쿠폰이나 예약 화면에는 유효기간 말고도 주문일, 발행일, 결제일 같은 날짜가 함께 있어요. 쏙은 캡처 속 글자를 기기 안에서 읽어 날짜 후보를 보여 줄 뿐, "
      "저절로 확정하지 않아요. 쿠폰 날짜가 가까워지면 맞는 날짜인지 물어볼 수 있어요. 날짜를 확인하거나 직접 고치면 그 날짜에 맞춰 기한을 알려 드려요. 기한과 별개로, 다시 보기 알림을 지원하는 버전에서는 원하는 시간을 고르면 한 번 더 알려 드려요."]),
    ("알림이 오지 않아요",
     [["휴대폰 설정에서 쏙의 알림이 켜져 있는지 확인해 주세요.",
       "안드로이드는 배터리 최적화가 앱을 멈추게 할 수 있어요. 앱 설정의 권한 목록에서 배터리 항목을 눌러 \"제한 없음\"으로 두면 감지와 알림이 안정적이에요.",
       "아이폰에서 캡처 알림을 켰다면 스크린샷을 사진 앱에 저장했는지, 사진 전체 접근과 단축어 자동화를 허용했는지 확인하세요. ‘쏙 바로 담기’ 단축어는 알림 없이 폴더를 고를 수 있어요.",
       "날짜 알림 시점은 앱 설정의 \"날짜 알림\"에서 고를 수 있어요."]]),
    ("내 사진은 어디에 저장되나요?",
     ["폴더에 담아도 원본은 갤러리나 사진 앱에 그대로 남아요. 쏙에서 찍은 사진과 앱에 따로 저장한 사본은 쏙 전용 공간에 있어요. 쏙은 개발자 서버, 로그인, 광고 없이 작동해요."]),
    ("‘내 사용 요약’이 보이지 않아요.",
     ["새 버전에서는 ‘내 사용 요약’에 쓰던 일별 사용 횟수를 기록하지 않아요. 업데이트 후 앱을 열면 기존 횟수와 기록 설정을 자동으로 지우려고 해요. 삭제에 실패하면 기기에 남을 수 있어요. 사진과 남은 무료 횟수, 이용권은 그대로예요.",
      "이전 버전에서는 설정 → 내 사용 요약에서 ‘사용 횟수 기록하기’를 끄면 새 기록을 멈춰요. 처음에는 켜져 있어요. ‘사용 기록 지우기’는 기존 기록만 지우고 무료 횟수와 이용권은 그대로 둬요.",
      "이 메뉴가 있는 버전은 최근 28일간의 사용 횟수를 이 기기에 기록해요. 자동으로 보내지 않아요. 원하면 합계를 미리 보고 메일 앱에서 직접 보낼 수 있어요. 자세한 내용은 개인정보 처리방침을 확인해 주세요."]),
]

SUPPORT_EN = [
    ("Find a saved photo again",
     ["Tap “View saved photo” after filing your first photo. Close the photo to see its folder. Opening it again does not use another free save.",
      "Turn on Weekend reminders in Settings to get at most one suggestion around 10 a.m. on Saturday. It will be a recipe or place saved 1 to 28 days ago. If there’s nothing to suggest, or you opened a recipe or place less than 72 hours before the reminder, ssok skips that week. Reminders you set yourself are unaffected."]),
    ("Contact",
     [f"For questions, problems or suggestions, email {CONTACT}. Including your phone model, OS version and app version helps us help you faster. "
      "You can also choose Send feedback in ssok Settings."]),
    ("Can I try ssok before paying?",
     ["On the welcome screen, tap “Try a sample without photo access” or “Try a sample”.",
      "File a sample coupon or recipe, then open its folder and find it again. You can do this without granting photo access or subscribing.",
      "The sample stays out of your library. Trying it does not set a reminder, start a subscription or use a free save."]),
    ("How do I save screenshots on Android?",
     [["Turn on screenshot detection in Settings. When you take a screenshot, pick a folder from the folder buttons in the corner of the screen or from the notification (the buttons appear when \"Display over other apps\" is allowed).",
       "Screenshots you skip are kept in Unsorted so you can file them later.",
       "For older screenshots, share them from your gallery → \"Keep in ssok\"."]]),
    ("How do I save with a button on iPhone?",
     ["Use the quick save shortcut to capture your screen and choose a folder right away. Tap “Sort later” to save to Unsorted for free. You don’t need to grant access to Photos or notifications.",
      ["Open “Add quick save shortcut” on the welcome screen or go to Settings → Action button or Back Tap in ssok. Follow the guide and confirm in Shortcuts.",
       "If you only see the Shortcuts Gallery, return to ssok and tap “Reopen Add Shortcut”. Choose one of the following options supported by your iPhone.",
       "If your iPhone has an Action button, go to Settings → Action Button → Shortcut → Choose a Shortcut. Select “쏙 바로 담기”. Press and hold the button to capture.",
       "For Back Tap, go to Settings → Accessibility → Touch → Back Tap. Choose Double Tap or Triple Tap, then select the same shortcut.",
       "The first time you use the shortcut, allow it to send the image to ssok. If you create your own shortcut and preset a folder, it saves directly to that folder."],
      "This shortcut saves the screenshot only in ssok. If you want to keep a copy, share it or make a backup before deleting it."]),
    ("Can I still take screenshots the usual way on iPhone?",
     ["Share the screenshot from its preview or Photos to ssok, or choose a photo in ssok. To collect new screenshots, open Settings → Collect new screenshots in ssok and grant full Photos access. New screenshots saved to Photos will appear when you open ssok.",
      "For optional screenshot alerts on iOS 27 or later, allow notifications on the same screen. Tap “Add screenshot alert shortcut” and confirm in Shortcuts. Tap the new card’s name (“ssok에서 새 캡처 확인”), then Edit → the blue arrow next to the save condition. Turn on Automation. Tap an alert to choose a folder.",
      "iPhone does not display folder buttons over other apps. Alerts can take tens of seconds. Once your screenshot is saved to Photos, you can open ssok to sort it without waiting."]),
    ("What can I use without ssok Pro?",
     ["You can try a sample coupon or recipe on Android and iPhone without paying.",
      "After you grant full photo access, your first cleanup of existing screenshots is free. You can resume it in Collected.",
      "Collecting new screenshots in Unsorted stays free. You have 20 free saves in total. Filing a new screenshot or photo for the first time uses one save per image. Starting a new photo record uses one save per record. Only successful saves count. Moving or refiling a saved capture uses no further saves. Deleting or undoing does not restore a save. After 20 saves you need ssok Pro to file new images outside the first cleanup batch or start new photo records.",
      "You can still open, use, finish and delete saved items, set date reminders, use cooking mode, create folders and add photos to an existing record without a plan. There are no ads."]),
    ("How does the free first month work?",
     ["If the store offers your account a free month, it begins when you subscribe to the monthly plan. To avoid being charged, cancel before the free trial ends on Android or at least 24 hours before it ends on iPhone.",
      "In South Korea, check the store’s request for consent before the trial becomes paid. Google Play cancels the subscription if you don’t consent by the deadline. The App Store requires your consent for paid renewal. Paid subscriptions renew monthly unless you cancel.",
      "On Google Play in South Korea, the monthly subscription is KRW 1,000 per month and the lifetime purchase is KRW 15,000 once. Both offer the same features. Check the relevant store purchase screen for iPhone prices, international prices and offer eligibility."]),
    ("How do I cancel my subscription?",
     ["### Android",
      "Google Play app → profile icon (top right) → Payments & subscriptions → Subscriptions → ssok → Cancel subscription.",
      "### iPhone",
      "Settings → Apple Account (your name at the top) → Subscriptions → ssok → Cancel Subscription. \"Manage subscription\" on the ssok Pro screen opens the same page.",
      "Deleting the App does not cancel a subscription. After cancelling, you keep access until the end of the paid period."]),
    ("How do I restore a purchase?",
     ["Sign in with the store account you used to buy Pro and tap “Restore purchase” on the ssok Pro screen. "
      "Access bought on Android cannot be used on iPhone, and access bought on iPhone cannot be used on Android."]),
    ("Where do I ask for a refund?",
     ["Payments are handled by Google and Apple, so refunds are requested from each store.",
      [f"Google Play: {PLAY_REFUND_EN}",
       f"App Store: {APPLE_REFUND}"]]),
    ("How do I move to a new phone?",
     ["In ssok, go to Settings → Switching phones → Create a backup file. On the new phone, import that file under Switching phones. "
      "Records, folders and photos taken in ssok come along. Original screenshots in your gallery or Photos library are not inside the backup file, so move them separately; "
      "if the same photos are on the new phone, ssok links them again. Purchases are restored through your store account, not the backup file.",
      "On iPhone, the file also includes private copies in ssok, including screenshots taken with the quick save shortcut."]),
    ("Why do I need to confirm dates?",
     ["Coupon and booking screens often show several dates, such as the order date, issue date or payment date, besides the expiry date. "
      "ssok suggests dates on your device and may ask you to check a coupon date as it approaches. Expiry reminders use the date you confirm or correct. On supported versions, you can also choose a one-time reminder to revisit a screenshot."]),
    ("I am not getting reminders",
     [["Check that notifications for ssok are allowed in your phone settings.",
       "On Android, battery optimization may stop the App. Tap the battery item in the App's permission list and set it to \"Unrestricted\" for reliable detection and reminders.",
       "For iPhone screenshot alerts, check that you saved the screenshot to Photos, granted full access and enabled the shortcut automation. The quick save shortcut lets you choose a folder without waiting for an alert.",
       "You can choose when date reminders arrive under \"Date reminders\" in the App's settings."]]),
    ("Where are my photos stored?",
     ["When you file a photo, the original stays in your gallery or Photos library. Photos taken in ssok and any private copies are in the App’s own storage. ssok works without a developer server, login or ads."]),
    ("Where is My activity?",
     ["We removed My activity from Settings and stopped recording daily counts for it. When you open ssok after updating, the app tries to clear the old counts and recording setting. This does not affect your photos, free saves or Pro access.",
      "If you still have My activity, go to Settings → My activity. Turn off Keep daily counts to stop recording new activity. It is on by default. Clear activity deletes past counts and leaves your free saves and Pro access unchanged.",
      "In versions with this menu, the last 28 days of counts stay on this device. Nothing is sent automatically. You can preview your totals and choose to send them from your email app. See the Privacy Policy for details."]),
]


SUPPORT_JA = [
    ("お問い合わせ", [f"設定の「ご意見を送る」からお問い合わせください。{CONTACT} にご連絡いただく際は、機種名、OS とアプリのバージョンをお知らせください。"]),
    ("写真へのアクセスを許可する前に試せますか？", ["最初の画面で「許可せずにサンプルで試す」または「サンプルで試す」を選びます。サンプルを保存して開き直しても、実際のライブラリには残りません。無料回数は減らず、購読も始まりません。"]),
    ("Android でスクリーンショットを保存するには", ["スクリーンショットの検出をオンにして撮影し、通知または画面上のボタンからフォルダを選びます。ボタンを表示するには、他のアプリの上に重ねて表示する権限が必要です。後で整理する場合は「未分類」から開けます。"]),
    ("iPhone で撮影してすぐにフォルダを選ぶには",
     ["最初の画面で「保存用ショートカットを追加」を選ぶか、ssok の設定から「ボタンですぐに保存」を開きます。案内に従ってショートカットを追加し、次のどちらかを設定します。",
      ["アクションボタンがある場合は、設定 → アクションボタン → ショートカットから「쏙 바로 담기」を選び、ボタンを長押しします。",
       "背面タップを使う場合は、設定 → アクセシビリティ → タッチ → 背面タップからダブルタップまたはトリプルタップを選び、同じショートカットを指定します。"],
      "初回は画像を ssok に渡すことを許可してください。撮影後にフォルダを選ぶか、「あとで整理」をタップして「未分類」に保存します。画像は ssok 内だけに保存されるため、削除前に書き出すかバックアップしてください。"]),
    ("iPhone でいつも通り撮影した画像を取り込むには", ["スクリーンショットのプレビューや写真アプリの共有メニューで ssok を選びます。設定の「新しいスクショを取り込む」で写真へのフルアクセスを許可すると、以降に写真アプリに保存したスクリーンショットを ssok を開いたときに取り込みます。",
      "iOS 27 以降で通知を受け取るには、通知を許可し、「スクショ通知のショートカットを追加」を選びます。ショートカットアプリで追加したカードを編集し、青い矢印をタップしてオートメーションをオンにしてください。"]),
    ("保存した写真を見返すには", ["最初の写真を保存したら「保存した写真を見る」をタップします。写真を閉じると保存先のフォルダが表示されます。設定で「週末に見返す」をオンにすると、土曜の午前10時ごろにレシピや場所を週1回までお知らせします。対象がない週や、直前の72時間以内にレシピや場所を開いた場合は通知しません。"]),
    ("無料の20回はいつ使いますか？", ["初回整理と「未分類」への保存は無料です。新しい写真を初めてフォルダに保存すると1枚につき1回、新しい撮影記録に最初の写真を保存すると1件につき1回、合計20回まで無料です。既存の記録への写真追加やフォルダ間の移動では回数は減りません。削除しても使用済みの回数は戻りません。"]),
    ("購入と解約について", ["月額プランと買い切りで利用できる機能は同じです。初月無料はストアが対象のアカウントに表示し、月額プランの購入を承認した場合に限ります。無料の20回を使い切っても、自動的に課金されることはありません。",
      "料金と更新条件は購入画面でご確認ください。月額プランは解約しない限り毎月自動更新されます。課金を避けるには Android では無料体験の終了前、iPhone では終了の24時間以上前に各ストアで解約してください。アプリの削除では解約されません。",
      "同じストアのアカウントで ssok Pro の「購入を復元」を選びます。異なるストアへの引き継ぎはできません。"]),
    ("機種変更の前に", ["設定の「機種変更のとき」でバックアップファイルを作り、新しい端末で読み込みます。ギャラリーや写真アプリにある元の写真は別途移してください。"]),
]


def esc(s):
    return html.escape(s, quote=False)


LINK = re.compile(r"(https://[^\s)]+[^\s).,]|[\w.+-]+@[\w-]+\.[\w.]+[^\s.,])")


def linkify(s):
    """이미 이스케이프한 문장에서 주소와 메일을 링크로."""
    def rep(m):
        t = m.group(0)
        href = t if t.startswith("https://") else f"mailto:{t}"
        return f'<a href="{href}">{t}</a>'
    return LINK.sub(rep, s)


def text(s):
    return linkify(esc(s))


def body(sections):
    out = []
    for title, parts in sections:
        out.append(f"<h2>{esc(title)}</h2>")
        for p in parts:
            if isinstance(p, list):
                out.append("<ul>" + "".join(f"<li>{text(i)}</li>" for i in p) + "</ul>")
            elif p.startswith("### "):
                out.append(f"<h3>{esc(p[4:])}</h3>")
            else:
                out.append(f"<p>{text(p)}</p>")
    return "\n".join(out)


def nav(current):
    items = [("index.html", "홈 · Home"), ("support.html", "고객 지원 · Support"),
             ("privacy.html", "개인정보 처리방침 · Privacy"), ("terms.html", "이용약관 · Terms")]
    return "<nav>" + "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{esc(t)}</a>' for h, t in items
    ) + "</nav>"


def page(file, title, inner):
    doc = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>{CSS}</style>
</head>
<body><div class="wrap">
{nav(file)}
{inner}
<footer>운영 · Operated by 플래너피규어(Planar Figure)<br>문의 · Contact <a href="mailto:{CONTACT}">{CONTACT}</a></footer>
</div></body>
</html>
"""
    (OUT / file).write_text(doc, encoding="utf-8")


def bilingual(file, ko_title, en_title, ko, en, dated=True):
    meta_ko = f"{APP_KO} · 시행일 {EFFECTIVE_KO}" if dated else f"{APP_KO} · 안드로이드 · 아이폰"
    meta_en = f"{APP_EN} · Effective {EFFECTIVE_EN}" if dated else f"{APP_EN} · Android · iPhone"
    if file == "privacy.html":
        if PRIVACY_EFFECTIVE_KO and PRIVACY_EFFECTIVE_EN:
            meta_ko = f"{APP_KO} · 시행일 {PRIVACY_EFFECTIVE_KO}"
            meta_en = f"{APP_EN} · Effective {PRIVACY_EFFECTIVE_EN}"
        else:
            meta_ko = f"{APP_KO} · 검토 초안 · 시행일 미정"
            meta_en = f"{APP_EN} · Review draft · Effective date pending"
    extra = ""
    ja_link = ""
    if file == "support.html":
        ja_link = ' · <a href="#ja">日本語</a>'
        extra = f"""
<div class="lang" lang="ja" id="ja">
<h1>サポート</h1>
{body(SUPPORT_JA)}
</div>
<section id="play-review">
<h2>Google Play 앱 심사 · Google Play app review</h2>
<p>쏙을 설치한 Android 기기에서 아래 링크를 열고 Play Console에 안내된 코드를 앱에서 입력하세요. 웹페이지에는 코드를 입력하지 마세요.</p>
<p lang="en">On an Android device with ssok installed, open the form below. Enter the code from Play Console only inside ssok. If the link does not open, use Chrome on the same device.</p>
<p><a href="intent://support/play-review#Intent;scheme=ssok;package=app.ssok;end">쏙에서 코드 입력 · Open review form in ssok</a></p>
</section>"""
    page(file, f"{ko_title} · {APP_KO}", f"""
<h1>{esc(ko_title)}</h1>
<p class="meta">{meta_ko} · <a href="#en">English</a>{ja_link}</p>
{body(ko)}
<div class="lang" id="en">
<h1>{esc(en_title)}</h1>
<p class="meta">{meta_en}</p>
{body(en)}
</div>{extra}""")


page("index.html", f"{APP_KO} · {APP_EN}", f"""
<h1>{esc(APP_KO)}</h1>
<p class="meta">Google Play · App Store: {esc(STORE_NAME_KO)} / {esc(STORE_NAME_EN)}</p>
<p>쿠폰·티켓, 가볼 곳, 레시피, 할 것처럼 나중에 쓸 스크린샷을 폴더에 쏙 모으고, 주차 위치와 영수증 같은 사진 기록을 남기는 앱이에요. 안드로이드와 아이폰에서 쓸 수 있어요. 캡처 속 글자는 휴대폰 안에서 읽고, 개발자 서버나 로그인·광고가 없어 사진이 개발자에게 전달되지 않아요.</p>
<p>An app for Android and iPhone that collects screenshots you will use later, such as coupons, tickets, places, recipes and to-dos, into folders, and keeps photo notes such as where you parked or your receipts. Text in captures is read on your phone, and with no developer server, no login and no ads, your photos are never sent to the developer.</p>
<ul>
<li><a href="support.html">고객 지원 · Support</a></li>
<li><a href="privacy.html">개인정보 처리방침 · Privacy Policy</a></li>
<li><a href="terms.html">이용약관 · Terms of Use</a></li>
</ul>""")

bilingual("support.html", "고객 지원", "Support", SUPPORT_KO, SUPPORT_EN, dated=False)
bilingual("privacy.html", "개인정보 처리방침", "Privacy Policy", PRIVACY_KO, PRIVACY_EN)
bilingual("terms.html", "이용약관", "Terms of Use", TERMS_KO, TERMS_EN)
print("ok")
