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
