# K-Travel Kit 경쟁사 모니터링 계획
매일 한 곳씩 순서대로 점검. 우리 사이트에 없거나 틀린 정보를 찾아 공식 출처로 재확인 후 반영.
작업 폴더: /home/claude/ktravelkit (GitHub 100m2023rj/ktravelkit). src/에서 수정 → python3 src/build.py → git push 하면 Cloudflare 자동 배포. zip 불필요.

## 순서 (14곳, 2주 주기)
1. Creatrip (creatrip.com/en/blog)
2. Trazy (blog.trazy.com)
3. Klook blog — Korea
4. Visit Korea (english.visitkorea.or.kr)
5. The Soul of Seoul (thesoulofseoul.net)
6. HaniSeoul (haniseoul.com)
7. Trip.com Korea guides
8. There She Goes Again (thereshegoesagain.org)
9. seoultourism.org
10. koreaexperience.com
11. NOL World (world.nol.com)
12. ivisitkorea.com
13. Best of Korea (bestofkorea.com)
14. 10 Magazine (10mag.com)

## 매일 체크 항목
- 그 사이트의 최근 글/핵심 가이드 주제 목록 vs 우리 페이지
- 우리에게 없는 실용 주제 → 새 페이지 또는 기존 페이지 보강
- 우리와 다른 사실(날짜·가격·규정) → 공식 출처로 확인, 맞는 쪽으로
- "Last checked" 날짜 갱신
- 필요한 사진 목록 업데이트

## 기록
- 2026-11-29: 초기 구축. K-ETA 2027 연장 반영(/k-eta-2027), 전자입국신고서 전용 페이지(/e-arrival-card, 법무부 안내 기준: 도착 3일 전~입국심사 전, 72시간 유효, 14세 미만 대리, 확인서 제시 불필요), 맛집/쇼핑/긴급 페이지 추가. 다음 점검: 1번 Creatrip
- 2026-11-29 저녁: GitHub→Cloudflare 자동배포 연결. /food→/kfood, /shopping→/kbeauty (301 리다이렉트).

## 인스타그램 모니터링 (사용자 요청 2026-11-29)
- 대상 계정: (사용자에게 받는 중)
- 매일 경쟁사 점검과 함께: 각 계정의 최근 게시물/릴스(지난 점검 이후) 확인 (Apify 인스타 수집)
- 새 정보(행사·축제·팝업·신규 가게·가격/규정 변경 등) → 공식 출처로 재확인 → 우리 말로 다시 써서 해당 페이지에 반영
- 금지: 캡션 복사, 사진·영상 다운로드/게시. 필요 시 사진은 사용자에게 요청
- 마지막으로 본 게시물 날짜를 계정별로 여기 기록
- 대상 계정: @samdori_archive, @seoultravel
- 2026-11-29 첫 점검(최근 30일, 23개 게시물): 겨울 페이지에 서울윈터페스타(12.11~1.31), 서울광장 스케이트장(12.18~2.9, ₩1,000), 뚝섬 크리스마스마켓(12.24~27)·한강 나이트 사우나(12.24~31), 보신각 타종, 겨울 길거리 간식, 반딧불이버스01 추가. 미반영(공식 확인 안 됨/외국인 관련도 낮음): 마곡 스케이트장, 개별 카페 리스트, 스키장 개장일 표.
- 마지막으로 본 게시물: samdori_archive 2026-11-29T10:30Z / seoultravel 2026-11-29T05:00Z

## 추가 과제 (사용자 요청 2026-11-29, 11/30부터)
A. 경쟁사 제휴 업체 리스트업: 경쟁사(오늘 점검 대상)가 소개·제휴한 업체(미용실, 맛집, 카페, 피부관리샵 등) →
   업체명 / 분야 / 위치(주소) / 공개된 업체 연락처(매장 전화, 이메일, 인스타, 웹사이트) / 공개된 대표자명(사업자정보 등) / 출처 URL / 경쟁사에서의 노출 형태(제휴·광고·추천).
   개인 휴대폰·개인 SNS 등 비공개 개인정보는 수집 안 함. 결과는 /home/claude/monitor/partners.csv에 누적, 사용자에게 Sheets로 공유.
B. 외국인 대상 '호텔로 당일/익일 배송' 쇼핑 서비스 조사 (당일 저녁까지 보장 여부, 대상 지역, 주문 마감 시각, 결제수단(해외카드), 언어, 배송비) → 확인되면 /kbeauty에 "Shop online, delivered to your hotel" 섹션 추가.
C. 제휴 프로그램: 신규 사이트도 받는 경로 조사(예: Travelpayouts 등 네트워크 경유 Klook/GetYourGuide, KKday 직접) → 가입 조건 정리해서 사용자에게 보고.
- 2026-11-30: #1 Creatrip 점검. Creatrip의 강점 = 미용실·피부과·한복 예약 판매(보증금/할인/creatrip only), 환전·공항버스·택시·코인락커 가이드. 반영: /kbeauty에 "호텔 당일 배송"(더현대 서울 투어리스트데스크: 15시 전→19시, 15~18시→22시, 쇼핑백 16,900원 / 올리브영 오늘드림) + "미용실·헤드스파·피부과 이용법"(외국인 미용성형 부가세 환급 2025.12.31 종료) + FAQ 2개. partners.csv 25곳(연락처 대부분 미확인 → 다음 회차 보강). 인스타: 새 게시물 1건(seoultravel 구의 족욕카페) — 외국인 관련도 낮아 미반영. 마지막 게시물: seoultravel 2026-11-30T01:00Z / samdori_archive 2026-11-29T10:30Z. 제휴경로: Travelpayouts(Klook·GetYourGuide·Viator 포함, 신규 사이트 가입 가능·프로젝트 심사 수일). 다음 점검: #2 Trazy. 다음 보강 후보: 한복대여 가이드, 환전 가이드, 공항버스.
- 2026-11-30: What's on(/whats-on) 추가. EVENTS 리스트(content_en.py)에 매 점검마다 새 행사 추가. 3개월마다 SEASON_LABEL과 목록 교체(다음: 2027년 3~5월 봄 시즌, 2월 중순까지 준비).
- 2026-11-30: Travelpayouts Drive — Targeted Offers OFF(사용자 승인). Insert Recommendations는 프로젝트 심사 중이라 스위치 없음 → 심사 끝나면 OFF 처리(사용자 승인 완료). GYG/Viator 승인 시 PARTNERS 링크 교체.
- 2026-11-30: /faq (50문항, src/pages/faq_data.py) 추가. 매 점검 때 r/koreatravel 주간 Quick Questions 스레드·Google "People also ask"에서 새 질문 1~3개 찾아 faq_data.py에 추가(공식 출처 확인). 확인 필요: 기후동행카드 단기권(1~7일) 2027년 유지 여부(30일권 종료·K-Pass 전환 보도 있음).
- 2026-11-30: 사용자 방침 — 관광지 티켓·액티비티·라스트미닛 등은 사용자가 직접 업체와 딜을 맺어 자체 판매 예정. 해당 페이지 버튼을 Klook/KKday 상품 딥링크로 바꾸지 말 것(투어 페이지 6개만 딥링크 완료).
- 2026-11-30: 화이트 크리스마스 테마 적용(style.css 하단 'White Christmas theme' 블록, build.py holiday-strip, HOME snow). 1월 초에 크리스마스 요소(🎀, holiday-strip 문구) → 설날/겨울 테마로 교체.

## Search Console 색인 요청 (100m2026rj 전체 권한 받음, 2026-11-30)
- 11/30 완료(10): /, /faq, /whats-on, /e-arrival-card, /k-eta-2027, /before-you-go, /tours, /kfood, /glow, /do. sitemap 재제출 → 26페이지 인식.
- 11번째(/winter)에서 '할당량 초과' → 하루 10개 한도.
- 12/1 오전 10시: '할당량 초과'(전날 18~19시 요청분의 24시간이 안 지남) → 12/1 19:30 KST에 재시도: everland-q-pass, hanbok-rental(신규), winter, what-to-wear, save-money, attraction-tickets, activities, beauty-salons, massage-spa, skin-clinics
- 다음: last-minute-deals, kbeauty, tips, emergency, about, contact, privacy, disclaimer
- 팁: 할당량은 약 24시간 단위로 풀리는 것으로 보임 → 매일 같은 시간대(저녁)에 요청
- 12/2: tips, emergency, about, contact, privacy, disclaimer
- 방법: Search Console 상단 검색(ref '검색' 버튼) → URL 입력 → '색인 생성 요청'. 이후 매일 '실적' 노출수/클릭수 확인.

- 2026-12-01: #2 Trazy 점검. Trazy 강점 = 한복대여 제휴(3355, 그날의한복, 아리한복, 한복남, 팰리스폭스, 한복남여), 스키장 가이드(2026-27), 계절 축제, KR Pass·T-money·SIM 가이드. 반영: 신규 /hanbok-rental 페이지(가격대, 궁궐 무료입장 규정 — 궁능유적본부 지침: 전통·생활한복 모두 인정, 상의만/하의만 착용은 불인정, 경복궁 화요일 휴궁, 겨울 운영시간, 문의 버튼) + 티켓 페이지·FAQ 링크, FAQ '규정 검토 중' 문구를 공식 지침 기준으로 수정. What's on에 서울시향 '환희의 송가'(12.17~18 예술의전당, ₩10,000~150,000, sac.or.kr 확인) 추가. partners.csv +6(Trazy 한복대여, 업체 연락처 미확인). 호텔배송(B): 더현대 서울 서비스 변동 없음(1월 글로벌 VIP 라운지 오픈 예정 보도).
- 인스타(12/1): 새 게시물 5건. 미반영: 별마당 서울시향×10CM 무료공연(12.12, 공식 2026 공지 확인 안 됨 → 내일 재확인), 겨울잠자기대회(12.20 DDP, 한국어 신청·외국인 관련도 낮음), 호텔 라운지 5곳·연희동 문구샵 8곳(개별 업장, 추후 Eat/쇼핑 리스트 후보). 마지막 게시물: seoultravel 2026-11-30T12:30Z / samdori_archive 2026-11-30T03:01Z.
- 방문자(Cloudflare, 봇 제외): 11/29 페이지뷰 36·방문 21, 11/30 페이지뷰 67·방문 44. 첫 구글 유입 3건, 해외 접속 PL·CA·LU·GB·DE·SG·CN.
- 다음 점검: #3 Klook blog Korea. 보강 후보: 환전 가이드, 공항버스, 스키장 가이드(Trazy 대비 약점).
- 2026-12-01: 예약 요청 기능 오픈. /book(일반 요청 폼, mailto → info@ktravelkit.com, 요청번호 KTK-YYMMDD-XXXX), 업체 상품 페이지 템플릿(src/pages/booking.py의 PRODUCTS에 dict 하나 추가 → /p-<slug>.html + 카테고리 카드 자동 생성), 데모 /p-demo-head-spa(noindex). Glow/Do/Eat 하단에 "Send a booking request" 박스. 큐패스·한복 문의 버튼도 /book으로 연결. 입점 제안서·영업 메일 문서: https://claude.ai/artifact/Jy6zGzpEZPjTDMaS1JRd6t , 업체용 화면 시안: https://claude.ai/artifact/5EBhwgqRb1geGsbJLEaqaR
- 다음 단계 후보: 요청이 월 30건 넘으면 이메일 대신 Cloudflare Worker+KV로 요청 저장·알림, 업체용 관리 화면 실제 구현, 해외카드 결제.
- 2026-12-01 19:30 KST 색인 요청 10건 완료: everland-q-pass, hanbok-rental, winter, what-to-wear, save-money, attraction-tickets, activities, beauty-salons, massage-spa, skin-clinics. 이미 색인됨 확인: winter, what-to-wear, save-money, attraction-tickets, activities, skin-clinics (사이트맵으로 자동 수집). 아직 미색인: everland-q-pass, hanbok-rental, beauty-salons, massage-spa. Search Console 개요: 구글 검색 클릭 2회(11/30).
- 12/2 19:30 KST 다음 10건: book, last-minute-deals, kbeauty, tips, emergency, faq(재요청), do, glow, kfood, contact
- 2026-12-02: ⚠️ 이전 작업 대화가 삭제되어 새 대화에서 복원. 저장소 src/monitor-plan.md로 plan.md 복구. partners.csv(31행: Creatrip 25 + Trazy 6)는 저장소에 없어 소실 → 헤더만 새로 만듦, 다음 회차부터 다시 수집(Creatrip·Trazy분 재수집 필요). 예약 작업도 새 대화로 다시 만듦.
- 2026-12-02: #3 Klook blog Korea 점검. Klook 블로그 강점 = Korea Rail Pass·서울→부산 일정, 서울 숙소 지역 가이드, 제주 렌터카, 입국 빠른 통과(SES), 스키 호텔. 반영: /before-you-go에 AREX 직통 ₩13,000(어린이 ₩9,500, T1 43분/T2 51분)·일반 ₩4,750/₩5,350 표 + "Between cities: KTX" 섹션(2026.9.1 KTX·SRT 통합·운임 평균 10% 인하·수서역, 코레일+ 앱, 10.1부터 2개월 전 예매, 동일구간 ±7일 무료 변경, KR Pass 2일 ₩131,000/3일 ₩186,000 손익). FAQ 3개 수정 + 2개 추가. 출처: 국토부·코레일 발표 보도(뉴시스·SBS Biz·매일신문·korea.kr). 미반영(다음 후보): 제주 렌터카·국제운전면허, SES 자동출입국, 서울 숙소 지역 가이드, 부산 가이드.
- 제휴 업체(A): Klook 블로그는 자체 판매 상품 위주라 제휴·소개 업체명이 거의 없음 → 이번 회차 0곳.
- 호텔배송(B): 더현대 서울 서비스 변동 확인 못 함(새 공지 없음).
- 인스타(12/2): 새 게시물 15건. 보류: 포켓몬 트리 빌리지(2026 서울빛초롱축제, 청계천 장통교, 12.11~1.31) — 서울시 공식 2026 공지 확인 안 됨 → 내일 재확인. 별마당 서울시향×10CM(12.12) — 여전히 공식 공지 없음 → 한 번 더 확인 후 없으면 제외. 미반영: GT아이스링크(강남, ₩15,000, 공식 확인 필요), 횡성 트윙클 크리스마스가든(12.18~27, 광고), 티하우스·불멍카페·하트디저트 리스트(개별 업장), 겨울잠자기대회 신청 12.4~14(한국어 신청), 서울 도심 마라톤 제한 검토(12.4 발표 예정, 미확정), 2027 서울색 블룸레드. 마지막 게시물: seoultravel 2026-12-02T06:00Z / samdori_archive 2026-12-02T02:33Z.
- 방문자(Cloudflare, 봇 제외, 12/1 UTC): 페이지뷰 9·방문 9, 구글 유입 1. 국가 KR3·US2·FR·AU·CA·DE. 인기: /, what-to-wear, book, hanbok-rental.
- 다음 점검: #4 Visit Korea (english.visitkorea.or.kr). 보강 후보: 환전 가이드, 스키장 가이드, 제주 렌터카, SES.
- 2026-12-02 19:30 KST 색인 요청 10건 완료(할당량 초과 없음): book, last-minute-deals, kbeauty, tips, emergency, faq, do, glow, kfood, contact. 10곳 모두 'URL이 Google에 등록되어 있음'(이미 색인됨) 상태였음 → 재크롤링 요청만 들어감. last-minute-deals는 완료 팝업 화면을 확인하지 못함(요청 버튼은 누름).
- 남은 미요청: about, privacy, disclaimer(중요도 낮음). 다음부터는 새로 만들거나 크게 고친 페이지만 요청(예: before-you-go — 12/2 KTX 섹션 추가).
- 2026-12-03: #4 Visit Korea 점검(사이트 직접 열람은 승인 대기로 막혀 검색 결과로 점검). 강점 = 1330 관광통역안내, 겨울축제 가이드, K-Tour Pass, 관광택시·시티투어버스 50% 할인 프로모션, 드론 규정. 우리 사이트에 1330은 이미 충분히 있음. 반영: /before-you-go KTX 섹션에 K-Tour Pass(₩15,000, 외국인 전용, 2026.10.1 부산 시범, Klook·Hop&Hop 판매, 부산행 교통 40% 할인 또는 코레일패스 할인 + 부산 유료 관광지 약 35곳 중 1곳 무료 + 제휴처 약 50곳 할인, 12.31 종료 예정) + FAQ 1개. What's on에 서울빛초롱축제(12.11~1.31, 18~23시, 청계광장~삼일교, 무료, 포켓몬 트리 빌리지 예정) 추가 — 대한민국 구석구석 축제 페이지·서울관광재단 기준. 출처: korea.net, 헤럴드경제, 코리아타임스.
- 제휴 업체(A): Visit Korea 'Events & Discounts' 노출 업체 6곳(CATCHTABLE, COCORY COLOR, 신세계면세점, 롯데백화점 대구점, WOWPASS, Hop&Hop) + Trazy 한복대여 6곳 이름만 재수집 = 12행. 주소·연락처는 모두 미확인 → 다음 회차 보강. Creatrip 25곳은 아직 재수집 못 함.
- 호텔배송(B): 변동 소식 없음.
- 인스타(12/3): 새 게시물 6건. 반영: 빛초롱축제(공식 확인됨). 제외: 별마당 서울시향×10CM(공식 공지 끝내 없음). 보류: 남산골 야간 방탈출(무료, ~12.13, 화~일 16~21시) — 공식 홈페이지 확인 필요. 미반영: 호텔 다이닝 5곳(개별 업장, 향후 Eat 후보), 서울 미디어아트 12곳 목록(광화문·DDP 일정은 이미 Winter Festival에 포함), 강철체력왕(서울시민 대상). 마지막 게시물: seoultravel 2026-12-03T01:00Z / samdori_archive 2026-12-02T08:14Z.
- 방문자(12/2 UTC, 봇 제외): 페이지뷰 11·방문 11, 미국5·캐나다3·독일2·대만1. 한국 접속 0 → 모두 외부 방문으로 보임. 구글 유입 표시 0.
- 다음 점검: #5 The Soul of Seoul. 보강 후보: 환전 가이드, 스키장 가이드, 제주 렌터카, SES. partners.csv는 src/monitor-partners.csv에도 백업.
- 2026-12-04: #5 The Soul of Seoul 점검(사이트 직접 열람은 승인 대기로 막혀 검색 결과로 점검). 강점 = 2006년부터 거주한 현지인 장문 가이드, Wise 트래블 카드·호프온호프오프 버스 제휴 링크, 한복대여·스키·설날·한강공원·성수동·인천 가이드. 반영: 신규 /money-in-korea(카드·현금·Global ATM 수수료 약 ₩3,600~4,000·1회 한도 약 ₩100만·환전 장소 비교·DCC 주의·T-money 현금 충전(Visit Korea 기준 해외카드 불가)) + FAQ 1개 + 절약 페이지 링크. 남산서울타워 2027.1~3월 리뉴얼 휴장(YTN 발표, 연합·중앙데일리 보도; 하단 서울타워플라자 식당은 운영, 사랑의 자물쇠 철거) → 티켓 페이지·패스 페이지 계산 예시 메모·What's on·FAQ 반영. What's on에 서울라이트 DDP 겨울(12.17~31, 무료, 31일 카운트다운 — 서울시 내손안에서울 기준) 추가.
- 인스타(12/4): 새 게시물 약 15건. 반영: 남산타워 휴장, 서울라이트 DDP 겨울. 제외: 남산골 야간 방탈출 — 공식 홈페이지 확인 불가(2026 기사엔 9.29~11.29로 나옴), 한국어 휴대폰 게임이라 외국인 관련도 낮음. 미반영(후보): 넥스트 크리에이티브 서울(DDP 12.10~13 무료, 플레이브 등), 롯데뮤지엄 미셸 들라크루아展(12.4~3.7, ₩20,000), 명동 미피스토어(12.3 오픈), 성수 테라로사 2.0·카페씨떼 크리스마스 팝업, 불멍카페·초코떡(개별 업장). 서울 도심 마라톤 제한은 12.4 발표 예정 → 다음 회차 확인. 마지막 게시물: seoultravel 2026-12-03T23:00Z / samdori_archive 2026-12-03T08:07Z.
- 제휴 업체(A): Soul of Seoul 4곳(Wise, 한복남, 한국의집, 시티투어버스) + Creatrip 재수집 5곳(박승철헤어 홍대, CHOP Hair, 순시키헤어, 더데이즈헤어, 머니박스 명동) = 총 21행. 한복남 경복궁점 주소·전화 보강(사직로 133-5, 0507-1475-8507).
- 호텔배송(B): 더현대 서울 러기지 딜리버리 변동 없음(15시 전→19시, 15~18시→22시, 쇼핑백 ₩16,900, 캐리어 ₩24,500~). 현대 외국인 VIP 멤버십(11.17)·H포인트 글로벌 출시 — 관광객 일반 관련도 낮음.
- 방문자(12/3 UTC, 봇 제외): 페이지뷰 25·방문 11, 한국18·미국6·영국1(한국은 대부분 내부 작업 추정). 구글 유입 4. 인기: /, whats-on, do, e-arrival-card, last-minute-deals, 차량대절 상품 페이지 1.
- 다음 점검: #6 HaniSeoul (haniseoul.com). 보강 후보: 스키장 가이드, 제주 렌터카, SES, 넥스트 크리에이티브 서울·롯데뮤지엄 전시 What's on 추가 검토. 새 페이지 색인 요청 대상: money-in-korea, korea-passes, p-seoul-private-car-charter.
- 2026-12-05: #6 HaniSeoul 점검(사이트 직접 열람 승인 대기 → 검색 결과로). 성격: 14개 언어 외국인 여행·생활 플랫폼 + 매장·병원 입점 페이지 판매(HaniSeoul Studio) + 투어·공항픽업·가이드 예약 → 우리와 사업모델 가장 유사. 강점 가이드: 스키장 비교(비발디 vs 용평), 공항 마스터 가이드(인천 T1/T2, 샤워실 등), 대중교통(환승 30분, 21시~07시 60분 규칙). 반영: 신규 /ski-korea(2026/27 개장일 표 — 모나용평 11.22, 하이원 11.24~3.21, 알펜시아 11.28 목표, 비발디 11월 말~3.1, 엘리시안강촌 12.4, 오크밸리 12.11, 곤지암 12월 둘째 주 목표, 지산 미발표; 당일치기 vs 숙박, 셔틀·KTX 진부/평창, 장갑·고글 대여 안 되는 곳 많음, FAQ 5) + 겨울·액티비티·Do 허브·옷차림에서 링크. 출처: 국제뉴스·위키트리(언론 보도 기준, 변동 가능 명시).
- 보강 후보 다음: 공항 가이드(인천 T1/T2·AREX·심야), 환승 규칙(Before you go에 추가), 제주 렌터카, SES.
- 인스타(12/5): 새 게시물 약 10건. 반영 없음. 후보: 명탐정 코난 방탈출 팝업(홍대 SKBD, 2027.1.15~3.1, 얼리버드 12.7 14시), 시그니엘 79층 라운지(아메리카노 ₩19,000), 씨랄라 워터파크(영등포, 종일권 ₩25,900 예약가), 12.10 오전 서울 눈 예보. 보류 유지: 넥스트 크리에이티브 서울(DDP 12.10~13)·롯데뮤지엄 들라크루아展 — 공식 확인 미완. 마라톤: 서울시 11.4 협의체 구성 발표, 구체 운영방안 12월 공고 예정 → 외국인 관련도 낮아 미반영. 마지막 게시물: seoultravel 2026-12-04T10:00Z / samdori_archive 2026-12-04T07:40Z.
- 제휴 업체(A): 한국의집(퇴계로36길 10, 02-3011-9200)·서울시티투어버스(세종대로 135-7, 02-777-6090) 보강, HaniSeoul·퍼플버스 추가 = 23행. 호텔배송(B): 더현대 서울 변동 없음.
- IndexNow: 키 파일 정상, /api/indexnow 제출 시 Bing 429 지속(Cloudflare Worker 발신 IP 제한 추정) → 네이버·얀덱스·빙 3곳 동시 제출로 변경. 다음 점검 때 /api/indexnow 호출 결과 확인.
- 예약 시스템(12/4 가동): D1 ktravelkit-bookings, 현재 예약 0건.
- 방문자(12/4 UTC, 봇 제외): 페이지뷰 10·방문 4, 한국8·미국2. 구글 유입 0. 대부분 사장님 테스트.
- 다음 점검: #7 Trip.com Korea guides.
- 2026-12-06: #7 Trip.com Korea guides 점검(검색 결과로). 강점: 국가별 언어판 다수, 가이드마다 자사 상품(AREX 할인 바우처·공항 픽업·렌터카·eSIM) 연결, 쿠폰. 우리 빈틈 = 공항 전용 페이지·심야 교통. 반영: 신규 /incheon-airport-to-seoul(T1/T2 구분, AREX 직통·일반, 리무진 ₩17,000~18,000, 심야버스 N6000·N6002 ₩17,000 / N6701·N6703 ₩18,000(인천공항공사), N6701·6703 티머니GO 예약, 택시 심야할증 22~23·02~04시 20%, 23~02시 40%(서울시), 통행료 승객 부담, 프라이빗 픽업 제휴 + 우리 차량대절 연결, FAQ 5) + Before you go 공항 섹션에서 링크. 아시아나 T2 이전(2026.1) 언급.
- 인스타(12/6): 새 게시물 약 3건(애프터눈티 카페 8곳, 연말 바·와인바 6곳). 반영 없음. 마지막 게시물: seoultravel 2026-12-05T05:00Z / samdori_archive 2026-12-05T01:46Z.
- 제휴 업체(A): Trip.com, K리무진, 공항리무진 추가 = 26행. 아이디어: Travelpayouts에서 Trip.com 제휴 가능 여부 확인(AREX 바우처 링크 수익화). 호텔배송(B): 변동 없음(전일 확인).
- 방문자(12/5 KST, 봇 제외): 페이지뷰 5·방문 1, 한국4·캐나다1. 구글 0. 예약 0건.
- 다음 점검: #8 There She Goes Again. 보강 후보: 대중교통 환승 규칙, 제주 렌터카, SES.
- 2026-12-07: #8 There She Goes Again 점검(검색 결과로). 성격: 한국 장기 거주 블로거, Trazy 협찬 글 다수(에버랜드·서울스카이·롯데월드). 강점: 5대 궁궐 종합 가이드, 겨울 생존 팁, 하이킹, 제주 빠른 가이드(한라산), 스키, 1일 레이오버 일정, 명동 호텔 10선. 반영: Before you go에 "Free transfers" 규칙 섹션 추가(하차 태그 필수, 30분/21~07시 60분, 최대 4회 환승, 같은 노선·지하철 재입장 불가, 1인 1카드, 06:30 이전 조조 20%) — 서울시 교통 누리집 기준 + FAQ(Getting around)에 1문항. 보강 후보: 5대 궁궐 비교 가이드, 레이오버(경유) 1일 일정, 제주 렌터카, SES.
- 인스타(12/7): 새 게시물 4건(정동 겨울 문구점 팝업 ~12월, 을지로 5,900원 백반, 신사 24시간 편지 소품샵, 애프터눈티). 반영 없음. 마지막 게시물: seoultravel 2026-12-06T07:00Z / samdori_archive 2026-12-06T07:01Z.
- 제휴 업체(A): 자판기카페·서울스카이·Trazy 추가 = 29행.
- 방문자(12/6 KST, 봇 제외): 페이지뷰 2·방문 2(독일1·미국1), 둘 다 홈 직접 유입. 구글 0. 예약 0건.
- 다음 점검: #9 seoultourism.org.
- 2026-12-07 (사용자 요청) 구글 Search Console 색인 요청 시작, 매일 10개. 현황: 색인 생성됨 32, 미생성 26(리디렉션 18·대체 표준 8 — 정상, .html/www 중복). 오늘 요청 10개: before-you-go, faq, korea-passes(미등록 '발견됨-색인 안 됨'이었음), p-seoul-private-car-charter, last-minute-deals, attraction-tickets, whats-on, winter, activities, do. 이미 등록 확인: incheon-airport-to-seoul, ski-korea, money-in-korea. 일일 점검 5-1단계에 추가.
- 2026-12-07 (사용자 요청) 사이트 구조 개편: japan-guide식 Destinations / Interests / Plan a trip. 신규 7페이지: destinations, seoul, seoul-neighborhoods, busan, jeju, interests, plan-a-trip. 상단 메뉴·모바일 탭바(Home/Places/Interests/Plan/SOS)·하단 링크·홈 상단 목적지 카드. IndexNow 41개 제출(네이버 200·얀덱스 202). 구글 색인 요청 11번째로 seoul 성공, 12번째(busan)에서 '할당량 초과' → 하루 한도 약 10~11개 확인.
- 내일(12/8) 구글 색인 요청 우선순위: busan, jeju, destinations, seoul-neighborhoods, interests, plan-a-trip, index(홈 개편), 그다음 오늘 고친 페이지.
- 다음 확장 후보(목적지 하위 페이지): 서울 5대 궁궐, 서울 시장, 부산 해운대 상세, 제주 동/서/남부, 제주 렌터카, 경주·강릉·전주 등 목적지 추가.
- 2026-12-07 (사용자 요청) 사이트 디자인 개편: Pretendard, 홈 사진 히어로+검색, 빠른 링크(지하철 노선색 동그라미), 목적지 사진 카드, 이모지 전부 제거(빌드 시 자동 제거). 사진은 Canva 생성(Seoul DAHdBaNfFiM, Busan DAHdBSsXbaA, Jeju DAHdBZ4FqmY, hero DAHdBQTjKvI) — 원본 다운로드가 작업 환경에서 막혀 미리보기(894px)로 임시 사용, 사용자에게 원본 첨부 요청함. 이후 다른 세션에서 홈·카드 디자인 추가 수정, /admin·PayPal 결제·바우처 추가됨(12/7 저녁).
- 2026-12-08: #9 seoultourism.org 점검(직접 열람은 승인 대기로 막혀 검색 결과로). 성격: 민간 영문 서울 가이드(서울관광재단 공식 아님), 궁궐 가이드가 강점(5대 궁궐 비교, 통합권, 문화가 있는 날, 2026.10 기준 가격). 우리 빈틈 = 궁궐 비교 전용 페이지. 반영: 신규 /seoul-palaces(5대 궁궐+종묘 비교표, 요금 경복궁·창덕궁 ₩3,000/창경궁·덕수궁·종묘 ₩1,000/경희궁 무료, 휴궁일, 통합관람권 ₩6,000·6개월·후원 제외(서울시 내손안에서울), 후원 +₩5,000 해설 관람, 외국인 18세 이하·65세 이상 무료, 겨울 관람시간, 하루 코스, 2027 관람료 인상 시기 '미정'·한복 무료 제도 검토 중(SBS Biz 10.8 국정감사 자료), FAQ 5) + 서울·티켓·관심사 페이지에서 링크. 티켓 페이지 "통합권이 5개 궁궐 포함" 오류 수정(4대궁+종묘).
- What's on: 롯데뮤지엄 미셸 들라크루아 회고전(12.4~2027.3.7, ₩20,000, 10:30~19:00, 코리아타임스·인터파크 기준) 추가. 넥스트 크리에이티브 서울(DDP 12.10~13): 공식 공지 끝내 확인 못 함 → 제외.
- 인스타(12/8): 새 게시물 4건(빛초롱 포켓몬 트리 영상, 국내 겨울 여행지 8곳, 효창동 카페 8곳, 의정부 미술도서관). 반영 없음. 마지막 게시물: seoultravel 2026-12-08T01:00Z / samdori_archive 2026-12-07T09:11Z.
- 제휴 업체(A): 코코리컬러(연희본점 연희로 193-3, 02-587-9022, 강남·홍대·명동점)·신세계면세점 명동(퇴계로 77) 보강, seoultourism.org·롯데뮤지엄·굿럭컴퍼니 추가 = 32행. 호텔배송(B): 더현대 서울 러기지 딜리버리 변동 없음(굿럭컴퍼니 제휴, 15시 전→19시, 15~18시→22시, 쇼핑백 ₩16,900, 캐리어 ₩24,500~). 현대 글로벌 VIP 멤버십 2027.2 시작(공항 픽업 등).
- 구글 색인 요청(5-1): 내장 브라우저 연결 안 됨(PC Claude 앱 꺼짐) → 건너뜀. IndexNow 호출도 승인 대기로 건너뜀. 다음 회차 우선순위: seoul-palaces, busan, jeju, destinations, seoul-neighborhoods, interests, plan-a-trip, index, whats-on.
- 방문자(12/7 KST, 봇 제외): 페이지뷰 59·방문 33, 한국47(대부분 작업)·미국11·캐나다1. 구글 유입 5. 인기: /, book, seoul, destinations. 예약: D1에 1건(KTK-261207-4A5C, 공항 편도 ₩90,000, 12.30, 상태 expired — 12/7 22:24 결제 테스트로 추정).
- 다음 점검: #10 koreaexperience.com. 보강 후보: 레이오버 1일 일정, 제주 렌터카, SES, 서울 시장 가이드.
- 2026-12-09: #10 koreaexperience.com 점검(직접 열람 대신 검색 결과). 성격: 민간 영문 사이트, 의료관광(성형·피부·치과)+여행, '가이드 650+·도구 22개' 표방, 글마다 확인일·출처 표기. 그쪽에 있고 우리에 없던 것: 인천 경유(분리 발권) 가이드, 전원 콘센트, 관광택시 앱(Taba·k.ride), 1330 안내(우리도 있음). 성형·피부 부가세 환급 종료(2025.12.31) 서술은 우리도 이미 정확(재도입 법안 계류, 11월 기준 미통과).
- 반영: 신규 /incheon-layover(공항 밖 나갈 수 있는지, 환승 구역은 K-ETA·전자입국신고 불필요, 제3국 경유 30일 무비자 B-2 조건(외교부), 무료 환승투어 24시간 이하·T1/T2 데스크 30분 전 등록·여권+탑승권(인천공항 공식), 시간대별 계획표, AREX 43/51분, FAQ 4) + 공항·여행 계획 페이지 링크. What's on에 한강 눈썰매장(여의도·뚝섬 12.18~2027.2.14, 09:00~17:00, 정비 12:00~12:45, 서울시 한강 겨울 축제 PDF; 요금은 작년 ₩6,000) 추가. 옷차림 페이지에 220V·C/F형 어댑터 안내 추가.
- 인스타(12/9): seoultravel 새 게시물 다수(마틸다 케이크, 석모도 미네랄스파, 원각사지 십층석탑 6일 한정 공개(국문 예약·회당 10명이라 제외), 신상 카페 8곳, 서울 눈썰매장 7곳 → 공식 확인 후 반영), samdori(T팩토리 성수 SEED VAULT 26 팝업 11.21~1.24, 광고). 마지막 게시물: seoultravel 2026-12-09T01:00Z / samdori 2026-12-08T08:19Z.
- 제휴 업체: koreaexperience.com, 강화석모도미네랄스파 추가 = 34행. 호텔배송(B): 변동 없음(더현대 러기지 딜리버리 유지).
- 구글 색인 요청: 내장 브라우저 도구 없음(PC Claude 앱 꺼짐) → 건너뜀. 다음 회차: seoul-palaces, incheon-layover, busan, jeju, destinations, seoul-neighborhoods, interests, plan-a-trip, index, whats-on.
- 방문자(12/8 KST, 봇 제외): 페이지뷰 2·방문 2(한국 1, 미국 1 홈 직접). 외부 방문자 사실상 1명. 새 예약 0.
- 다음 점검: #11 NOL World(world.nol.com). 보강 후보: 제주 렌터카, SES, 서울 시장 가이드, 관광택시 앱 비교.
