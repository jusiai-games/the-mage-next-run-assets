# 게임 에셋

현재 적용 버전은 `v1`이다. 다음 버전은 같은 패키지 구조로 `v2/`에 추가한다.

화면과 상태별 사용처는 [이미지 사용 안내](IMAGE-USAGE.md)를 참고한다.

메인 화면의 석문에 마법광을 추가하고 초원 원경·전경, 캐릭터, 주문 HUD와 원소 효과의 색을 다듬었다.

캐릭터 공통 셀은 32×32px, 발 피벗은 좌상단 기준 (16, 28), 32 PPU다. PNG 시트의 분할 정보는 같은 이름의 `.sprite.json`을 참고한다.

| 에셋 | 프레임과 타이밍 |
| --- | --- |
| [마법사 주인공](v1/wizard/README.md) | 걷기 10, 대기 5, 시전 8, 쓰러짐 6. 시전 시작 100ms에 발사 |
| [마을과 길의 빈손 NPC](v1/town-npcs/README.md) | 12종, 총 84프레임. 각 캐릭터 대기 1, 걷기 6. 걷기 한 주기 400ms |
| [초원 슬라임](v1/meadow-slime/README.md) | 전진 18, 공격 6, 대기 3, 피격 4, 사망 4. 전진 한 주기 540ms, 공격 판정 275ms |
| [고블린과 왕관 슬라임](v1/monster-state-sprites/README.md) | 6종, 총 200프레임. 전진·돌진·공격·사망 상태와 대기·피격 클립 |
| [잿갈기 우두머리](v1/monster-state-sprites/wolf-pack-boss/README.md) | 64×64px, 상태별 시트 6개와 총 33프레임. 물기 접점 275ms |
| [초원 전투 타일맵](v1/meadow-tilemap/README.md) | 타이틀·스테이지 시작·전투용 Tiled 맵 4종과 Unity 스크립트 |
| [스테이지 시작 화면 3종](v1/meadow-tilemap/stages/README.md) | 들꽃 언덕·솔바람 고개·노을마루의 원경, 지면, 제목 및 Tiled 지형 |
| [모바일 초원](v1/meadow-wave-mobile/README.md) | 160×352 화면, 16×16 타일, 24×24 주문 슬롯 |
| [Spells to Go UI](v1/spells-to-go-ui/README.md) | Unity 9슬라이스 버튼과 패널, 인벤토리 슬롯과 아이템, 내 화력과 웨이브 필요 화력 아이콘 |
| [나무 명판 주문 카드](v1/wood-spell-cards/README.md) | v1 초안. 기본 주문 삽화 5종, 빈 슬롯, 발동 테두리, 충전 게이지 |
| [머리 위 체력바](v1/health-bars/README.md) | 24×6px A안 공용 프레임. 몬스터 체력, 마법사 체력, 매직 실드 흡수량 |
| [보스 체력바](v1/health-bars/boss-health-bar/README.md) | 8×8px 타일로 조립한 전투 상단 HUD와 136×32px 빈 이름판 프레임, 체력 및 피격 잔상 |
| [결과와 웨이브 알림](v1/wave-notices/README.md) | 결과 요약형과 버프·패널티 픽셀 소거형 |
| [웨이브 클리어 두루마리](v1/wave-notices/wave-clear/README.md) | 8×8px Tiled 맵과 160×56px 투명 스프라이트 46프레임. 2.30초 1회 재생 |
| [웨이브 진행줄](v1/wave-notices/wave-progress/README.md) | 160×48px Tiled 상단 오버레이, 일반 룬과 보스 표식 각 3상태, 런타임 문구 배치 |
| [스테이지 획득 재화 HUD](v1/stage-reward-hud/README.md) | 골드·젬 각 16×16px, 패널 32×33px, 왼쪽 상단 오버레이와 드롭·습득·도착 이펙트 6종. 이펙트당 24×24px 셀 5장, 200ms |
| [웨이브 효과 룬 슬롯](v1/wave-notices/rune-slot/README.md) | 8×8px UI 타일, 추첨·버프·패널티 상태, 초원 효과 클래스 14개의 24×24px 아이콘 |
| [웨이브 목표 버스트 발판](v1/wave-notices/burst-platform/README.md) | 8×8px Tiled 조립 맵, 칩 썸 3상태, 발판 5프레임과 일치·초과 이펙트 |
| [앤티크 룰렛 외장](v1/hit-roulette/antique-cabinet/README.md) | 다리 없는 목재 룰렛 외장 130×85px, Unity 배치 데이터 |
| [쌍둥이 나무 드럼 룰렛](v1/hit-roulette/README.md) | 8×8px Tiled 통합 맵 1종, 상태별 맵 8종과 컴포넌트 맵 6종. 레버, 셔터, 고정 합계 숫자와 이동 썸 |
| [기본 주문 이펙트 5종](v1/spell-effects/README.md) | 아이스 볼트·파이어 볼트·매직 미사일의 축소형 B안 7장, 차지드 볼트와 매직 실드 3장, Unity 분할 안내 |
| [확장 주문 이펙트와 아이콘 4종](v1/spell-effects/expanded-spells/README.md) | Frost Nova, Inferno, Lightning, Multi Magic Missile의 투명 시트와 카드 아이콘 4장. 인페르노는 용머리 불지팡이, 위아래 90° 조준 포즈 7종과 방향별 화염 시트를 사용 |
| [몬스터 원소 피격 이펙트](v1/spell-effects/elemental-status/README.md) | 화상 잔불 8프레임, 감전 스파크 12프레임, 냉기 착색 셰이더. 기본 표시 시간 1.5초 |
| [초원 타일과 마법사 그림자](v1/meadow-terrain/meadow/layout.json) | 타일 16×16 |
| [게임 팔레트](../palettes/README.md) | 제작 원본의 HEX와 최신 내보내기 팔레트 출처 |

마법사 시전 시작 100ms에 투사체를 발사한다. 시트의 프레임 순서와 피벗은 각 .sprite.json, 재생 시간과 이벤트는 각 timing.json 또는 슬라임의 animation.json에 있다.
