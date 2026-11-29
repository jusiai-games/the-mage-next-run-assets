# 쌍둥이 나무 드럼 룰렛 v1

[상태 비교](preview.png) · [동작 미리보기](preview.gif) · [배치 및 타이밍](manifest.json)

웨이브 준비 화면에서 레버를 당겨 숫자와 주문을 뽑는다. 합계 숫자는 게이지 왼쪽 절반의 가운데인 `(44, 170)`에 고정한다. 당첨 숫자가 이 위치에 도착하면 합계를 갱신하고, 채움과 썸을 새 위치로 움직인다. 목표 숫자는 `(135, 170)`에 고정한다. 주문은 아래 획득 카드 줄 끝에 추가한다.

## Tiled

모든 맵은 160×352px 화면과 8×8px 타일을 사용한다. 좌표 원점은 화면 좌상단이다. [공용 타일셋](tilemap/hit-roulette.tsj)과 아틀라스를 맵과 같은 폴더에 둔다. 숨겨진 ‘런타임 배치’ 레이어에는 텍스트, 릴 클립, 버튼과 결과 이동 기준점이 있다.

| 통합·상태별 맵 | 표시 상태 |
| --- | --- |
| [통합 조립](tilemap/hit-roulette.tmj) | 준비 그룹과 전투 공용 카드 패널. 레이어에서 각 상태 전환 |
| [준비](tilemap/ready.tmj) · [회전](tilemap/rolling.tmj) · [정지](tilemap/stopped.tmj) | 열린 후보, 좁아진 회전 창, 양쪽 릴의 당첨 위치 |
| [결과 도착](tilemap/results.tmj) · [셔터 닫힘](tilemap/shutter-closed.tmj) · [새 후보](tilemap/refreshed.tmj) | 합계와 카드 반영, 셔터 충돌, 숫자·주문 후보 3개씩 공개 |
| [웨이브 시작](tilemap/wave-start.tmj) · [전투](tilemap/battle.tmj) | 준비 그룹을 숨기고 획득 카드 패널을 유지. 시작 맵은 알림판도 표시 |

| 컴포넌트 맵 | 구성 |
| --- | --- |
| [합계 게이지](tilemap/sum-gauge.tmj) | 목표 미달·일치·초과, 고정 숫자 위치와 썸 이동 기준 |
| [숫자·주문 릴](tilemap/reels.tmj) | 프레임, 회전·정지·교체, 셔터와 충돌 효과 |
| [레버](tilemap/lever.tmj) · [웨이브 시작 버튼](tilemap/wave-start-button.tmj) | 입력 영역, 기본·당김·비활성 상태와 버튼 문구 위치 |
| [획득 카드 패널](tilemap/acquired-cards.tmj) · [시작 알림](tilemap/wave-start-notice.tmj) | 카드 줄과 알림판의 화면 배치 |

상태별 맵의 예시 주문 그림과 카드는 조립 확인용 레이어다. 게임에서 후보와 보유 주문을 받으면 `sprites/reel-*.png`와 `sprites/card-*.png`를 배치한다. Tiled 화면은 UI만 담으며 실제 전장 위에 쌓는다.

## Unity

`sprites/`의 개별 PNG와 `.meta`를 함께 사용한다. Point, 무압축, 32 PPU, Full Rect를 설정했다. 제목, 버튼 문구, 웨이브 번호와 숫자는 런타임에서 그린다. 트랙과 썸, 목표선 및 일치·초과 이펙트는 [기존 버스트 발판](../wave-notices/burst-platform/README.md)과 같은 그림을 쓰며, [기본 주문 매핑](../wood-spell-cards/skill-art/basic/manifest.json)의 주문 ID를 사용한다.

- 숫자 릴은 700ms, 주문 릴은 870ms에 정지한다. 당첨 숫자는 1140ms에 고정 숫자판에 도착하고 주문 카드는 1250ms에 카드 줄에 도착한다. 썸 이동은 160ms다.
- 1320~1400ms에 셔터가 완전히 닫힌다. 1450ms에 후보를 교체한다. 1520~1720ms에 셔터가 열리고 입력을 받는다.
- 웨이브 시작 때 준비 패널을 240ms에 걸쳐 카드 패널 뒤로 접는다. 카드 패널은 같은 위치에 유지한다. 시작 알림은 660ms 동안 표시하고 웨이브 종료 때 준비 패널을 280ms에 걸쳐 다시 펼친다.
