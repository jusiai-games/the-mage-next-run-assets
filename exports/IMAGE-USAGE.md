# 이미지 사용 안내

게임에 적용할 이미지는 `exports/v1/`에서 고른다. 각 패키지의 README, JSON 및 Unity `.meta`에서 배치·분할·피벗·타이밍을 확인한다. 표의 패턴은 해당 패키지 기준이며 같은 종류의 파일 전체에 적용한다.

화면에 표시하는 제목, 버튼 문구와 숫자는 게임 UI가 그린다. 검토용 PNG와 GIF의 예시 문구는 화면 배치 참고용이다.

| 패키지·이미지 | 게임에서 쓰는 경우 |
| --- | --- |
| [wizard](v1/wizard/README.md) · `walk/`, `idle/`, `cast/`, `fall/` PNG | 주인공의 짧은 보폭 걷기 10장, 대기 5장, 시전 8장, 손을 짚고 옆으로 엎어지는 쓰러짐 6장 |
| [wizard/rig-motion](v1/wizard/rig-motion/README.md) · `wizard-rig-motion.png` | 주인공의 지팡이·칼·활 걷기와 지팡이 시전 2종. 프레임 순서와 수정 끝 발사 좌표는 패키지의 `timing.json`을 참고한다. |
| [wizard/body-motion](v1/wizard/body-motion/README.md) · `wizard-body-motion.png`, `wizard-skeleton-frames.png` | 주인공의 대기·걷기·전진·시전·쓰러짐 몸 애니메이션 29장. 골격 시트와 좌표는 같은 프레임의 관절·접지를 보여 주는 제작 가이드다. |
| wizard/body-motion · `skeleton-comparison.gif`, `skeleton-comparison.png` | 이전 인간형 골격과 현재 마법사 골격의 걷기·시전·쓰러짐을 나란히 보여 주는 검토 자료 |
| [wizard-title-hero](v1/wizard-title-hero/README.md) · `idle/`, `walk/`, `cast/`, `fall/` PNG | 채택된 마법사의 제작 시트와 비교판. 게임 적용에는 위 wizard 패키지 사용 |
| [마을과 길의 빈손 NPC](v1/town-npcs/README.md) · `sprites/*.png` | 아동부터 노년까지의 인간형 NPC 12종. 대기 1장과 제자리 걷기 6장, 32×32px 셀과 발 피벗 (16, 28). [프레임과 재생 시간](v1/town-npcs/manifest.json), [프레임별 손 관절과 접지](v1/town-npcs/skeleton-poses.json) |
| [야생 동물 몬스터](v1/monster-state-sprites/wildlife/README.md) · 멧돼지·늑대·여우의 상태별 PNG | 초원 일반 몬스터 3종의 대기·전진·돌진·공격·피격·사망. 32×32px 셀, 발 피벗 (16, 28). [매니페스트](v1/monster-state-sprites/animation.json)에 상태별 시트와 분할·재생 정보, 공격 접점을 연결한다. |
| [버섯 몬스터 3종](v1/monster-state-sprites/mushroom-monsters/README.md) · 상태별 몸체와 공격 이펙트 PNG | 32×32px 일반 몬스터. 붉은갓의 돌진 물기, 포자갓의 낮은 독 숨결, 이끼갓의 원형 포자 폭발. [상태와 타이밍](v1/monster-state-sprites/animation.json) |
| [검게 탄 빈 고목](v1/monster-state-sprites/charred-hollow/README.md) · 상태별 몸체와 공격 팔 확장 PNG | 64×64px 보스. 320ms에 내려 할퀴고, 팔 확장은 몸체와 같은 발 피벗에 맞춘다. [상태와 타이밍](v1/monster-state-sprites/animation.json) |
| [잿갈기 우두머리](v1/monster-state-sprites/wolf-pack-boss/README.md) · 늑대 보스 상태별 PNG | 초원 단독 보스의 대기·전진·돌진·공격·피격·사망. 64×64px 셀, 발 피벗 (32, 56). 물기 접점은 공격 275ms에 (3, 47)이다. |
| [meadow-slime](v1/meadow-slime/README.md) · `advance/`, `idle/`, `attack/`, `hurt/`, `death/` PNG, `meadow_slime_shadow.png` | 초원 슬라임의 다섯 상태와 발밑 그림자 |
| [붉은 용](v1/monster-state-sprites/red-dragon/README.md) · 상태별 `red_dragon_*.png` | 96×96px 대형 보스의 대기·전진·돌진·물기·피격·사망. 발 피벗 (48, 84), 그림자 3배. 물기 접점은 공격 275ms에 (2, 50)이다. [상태와 타이밍](v1/monster-state-sprites/animation.json) |
| [몬스터 공용 사망 이펙트](v1/monster-state-sprites/death-burst/README.md) · `death_burst.py`, `examples/` | 일반 몬스터와 보스의 사망 직전 실루엣을 흰색으로 한 번 표시한 뒤 픽셀 파편으로 흩어지게 한다. [재생 타이밍과 배치](v1/monster-state-sprites/death-burst/manifest.json) |
| [monster-state-sprites](v1/monster-state-sprites/README.md) · 몬스터별 `*_advance.png`, `*_charge.png`, `*_attack.png`, `*_dead.png`, `*_idle.png`, `*_hurt.png` | 고블린 정찰병·방패병(32px), 왕관 슬라임·홉고블린 전쟁대장·고블린 족장(64px), 붉은 용(96px)의 전진·돌진·공격·사망 및 대기·피격. [매니페스트](v1/monster-state-sprites/animation.json)에 팔레트, 접지와 골격, 장비별 타격점과 발사점을 연결한다 |
| [meadow-terrain](v1/meadow-terrain/meadow/layout.json) · `meadow/terrain.png`, `atlas/hood_staff_meadow.png`, `wizard-shadow.png` | 초원 지형 배치용 이미지, 해당 맵용 지형 타일 아틀라스, 마법사 발밑 그림자 |
| [meadow-tilemap](v1/meadow-tilemap/README.md) · `game-title-*.png` | 타이틀의 원경·구름·전경 레이어 |
| [챕터 1 홈 화면](v1/meadow-tilemap/chapter-01-home/README.md) · `background.png`, `button-game-start.png` | 마법사가 포함된 홈 배경과 투명 게임 시작 버튼 |
| [meadow-tilemap/stages](v1/meadow-tilemap/stages/README.md) · `stage-{01,02,03}/stage-*.png`, `stage-start.tmj`, `terrain.tmj` | 스테이지 시작 화면의 산·언덕·지면, 빈 명판 전경과 화면·지형 맵 |
| meadow-tilemap/stages · `button-battle-start.png`, `stage-*/stage-start-title.png` | 문구 없는 공통 전투 시작 버튼과 버튼을 분리한 빈 명판 전경 |
| meadow-tilemap/stages · `stage-arrow-*.png` | 전투 시작 화면의 19×19px 이전·다음 스테이지 화살표. 스테이지 1에서는 왼쪽을 숨기고, 마지막 스테이지에서는 오른쪽 비활성 이미지를 표시한다. |
| meadow-tilemap/stages · `button-inventory*.png` | 전투 시작 화면의 31×25px 가죽 배낭 인벤토리 탭. 왼쪽 가장자리 (0, 163)에 고정하고, 인벤토리를 열 수 없을 때는 비활성 이미지를 표시한다. |
| meadow-tilemap/stages · `button-shop*.png`, `button-skill-shop*.png`, `shop-buttons.tmj` | 스테이지 1~3의 일반 상점과 마법책 스킬 상점 탭. 오른쪽 가장자리의 (129, 163)과 (129, 193)에 각각 31×25px로 고정한다. 전투 시작 전에는 상점별 이용 가능 여부에 따라 기본 또는 비활성 이미지를 표시한다. |
| meadow-tilemap · `tilemap/stage-slime-hop.png` | 스테이지 시작 화면 공통 슬라임 점프 |
| meadow-tilemap · `meadow-ui-tiles.png`, `sprites/*-face.png`, `sprites/*-cooldown-edge.png`, `sprites/ready-rim.png`, `sprites/slot-frame.png` | 타일맵용 UI 시트, 주문별 슬롯 앞면·재사용 대기 테두리, 준비 상태 테두리, 슬롯 프레임 |
| [meadow-wave-mobile](v1/meadow-wave-mobile/README.md) · `distant-meadow.png`, `meadow-terrain.png`, `meadow-hedge.png`, `atlas/meadow_wave.png`, `wizard-idle.png` | 세로형 초원의 원경·전투 지형·덤불, 타일 조립용 아틀라스, 전투 위치의 마법사 대기 이미지 |
| [meadow-wave-mobile/detailed](v1/meadow-wave-mobile/detailed/README.md) · `mountains.png`, `foothills.png`, `battlefield.png`, `battle.tmj`, `terrain.tmj` | 스테이지 1~3 전투용 산·언덕·지면과 화면·지형 맵. 마법사 118%, 슬라임 75% 표시 배율 적용 참고 |
| meadow-wave-mobile · `spell-panel.png`, `spell-slots.png` | 세로형 전투 하단 배경과 24×24 슬롯 시트. 슬롯 배치는 `spell-slots.json` 참고 |
| [spell-effects](v1/spell-effects/README.md) · `compact-bolts/*.png` | 아이스 볼트, 파이어 볼트, 매직 미사일의 축소형 B안. [매니페스트](v1/spell-effects/compact-bolts/manifest.json)에서 각 주문의 시전·비행·적중을 연결한다. 아이스 볼트는 회전 비행 시트와 별도의 월드 고정 파편 시트를 쓴다. |
| spell-effects · `spritesheets/{lightning,arcane}/*.png` | 차지드 볼트와 매직 실드의 비행·오라·피격 시트. [분할 데이터](v1/spell-effects/unity-slicing.json)에서 재생과 배치를 확인한다. |
| [spell-effects/expanded-spells](v1/spell-effects/expanded-spells/README.md) · `effects/*.png`, `icons/*.png` | Frost Nova 지면 파문과 앞뒤 빙정 3층(48×20 타원 판정), Inferno 용머리 불지팡이의 위아래 90° 조준과 한 줄기 화염, Lightning 관통 전기파, Multi Magic Missile의 구체·유도탄. 카드 아이콘, 배치·타이밍은 [매니페스트](v1/spell-effects/expanded-spells/manifest.json)를 참고한다. |
| [spell-effects/elemental-status](v1/spell-effects/elemental-status/README.md) · `burn.png`, `shock.png`, `ChilledSprite.shader` | 원소 공격에 적중한 몬스터의 공용 화상 잔불, 감전 스파크, 냉기 착색. 몸통을 따라 표시하며 기본 1.5초 재생한다. [프레임과 타이밍](v1/spell-effects/elemental-status/manifest.json) |
| [spells-to-go-ui](v1/spells-to-go-ui/README.md) · `button-{normal,highlighted,pressed,disabled}.png` | 기본·강조/선택·눌림·비활성 버튼 상태 |
| spells-to-go-ui · `sacrifice-icon.png` | 웨이브 준비에서 희생 카드 선택을 시작하는 버튼 위에 겹치는 26×26px 불타는 주문 카드 아이콘 |
| spells-to-go-ui · `player-power-icon.png`, `wave-power-icon.png` | 작전과 전투의 상단 화력 표시. 내 화력에는 교차검, 웨이브 필요 화력에는 해골과 교차검을 숫자 왼쪽에 배치한다. 두 아이콘과 `shield-icon.png`는 24×24px 캔버스의 같은 22×22px 영역을 채운다. |
| spells-to-go-ui · `NoticeParchment.png` | 웨이브 예고, 선택 안내, 희생 확인, 스테이지 결과 등 공용 알림의 나무틀 양피지 |
| spells-to-go-ui · `dialogue.png`, `speaker-scroll.png`, `dialogue-next.png` | 캐릭터 대화의 나무틀 양피지 본체와 높이 34px 화자 이름표. 대사 표시가 끝나면 본체 오른쪽 아래에 다음 표시를 켠다. [배치와 표시 시점](v1/spells-to-go-ui/package/dialogue.json) |
| spells-to-go-ui · `panel.png`, `dialogue-tail.png`, `nameplate.png` | 인벤토리·보상용 패널, 말풍선 형태로 배치할 때 붙이는 대화 꼬리, 남색 보조 이름판 |
| spells-to-go-ui · `spell-clasp.png`, `panel-crest.png` | 이름판의 주문 문양과 패널 상단 장식 |
| spells-to-go-ui · `inventory-slot-*.png`, `inventory-{potion,rune,scroll}.png` | 인벤토리 기본·선택·잠금 슬롯과 그 위에 놓는 아이템 아이콘 |
| spells-to-go-ui · `shield-icon.png` | 방어 관련 표시의 숫자나 라벨 왼쪽에 놓는 24×24px 파란 방패 단독 아이콘. 화력 아이콘과 같은 22×22px 영역을 채운다. |
| spells-to-go-ui · `package/Reference/ui-tiles-12px.png` | Tiled 등에서 UI를 직접 조립할 때 쓰는 12px 타일 배열 |
| [wood-spell-cards](v1/wood-spell-cards/README.md) · `Card{Fire,Lightning,Ice}.png`, `SlotEmpty.png`, `SlotFlash.png`, `Charge{Track,Fill}.png` | 손패·장착·전투 카드 원소별 앞면, 빈 장착 슬롯, 발동 강조, 충전 게이지 |
| wood-spell-cards · [기본 주문 카드 삽화 5종](v1/wood-spell-cards/skill-art/basic/manifest.json) | 기본 전투 주문 다섯 장은 이 매핑의 art와 frame을 합성한다. 매직 미사일는 푸른 화살, 차지드 볼트는 큰 번개 조각과 두 작은 파편 삽화를 쓴다. |
| wood-spell-cards · `rune/slate-rune.png` | 주문 카드 왼쪽 위 (3, 3)에 놓는 11×11px 석판 룬. 게임 UI가 안쪽 면 중앙에 한 자리 숫자를 그린다. [배치 정보](v1/wood-spell-cards/rune/manifest.json) |
| wood-spell-cards · `sacrifice/embers-{mask,overlay}.png` | 선택한 카드를 희생할 때 카드와 글씨가 타들어 가는 마스크와 불씨 |
| wood-spell-cards · `number-change/scan-{mask,overlay}.png` | 희생 후 다른 카드의 이전 숫자만 스캔해 지우는 마스크와 불티 |
| [health-bars](v1/health-bars/README.md) · `hp-frame.png`, `hp-{fill,chip}.png`, `wizard-fill.png`, `shield-{fill,chip}.png` | 머리 위 24×6px 공용 프레임. 적색 몬스터 체력, 청록색 마법사 체력, 마법사 체력바 2px 위에 표시하는 연보라색 매직 실드 흡수량 |
| [health-bars/damage-numbers](v1/health-bars/damage-numbers/README.md) · `manifest.json` | 마법사 피격 시 게임 UI가 0~9와 마이너스 기호를 조합한다. 코랄색 피해량은 머리 위에서 600ms 동안 위로 떠오른다. |
| [health-bars/boss-health-bar](v1/health-bars/boss-health-bar/README.md) · `tilemap/boss-health-bar.tmj`, `sprites/boss-hp-*.png` | 보스 전투 상단의 136×32px 체력바. 여백을 둔 빈 이름판, 붉은 체력과 금빛 피격 잔상을 사용한다. |
| [wave-notices](v1/wave-notices/README.md) · `{victory,defeat}-rule.png` | 결과 요약형 결과창에서 승리/패배에 맞춰 쓰는 장식선 |
| wave-notices · `{buff,penalty}-card.png`, `erase-mask.png`, `{buff,penalty}-erase.png` | 웨이브 효과 알림 카드와 퇴장용 픽셀 소거 마스크·파티클 |
| [wave-notices/wave-clear](v1/wave-notices/wave-clear/README.md) · `tilemap/wave-clear.tmj`, `sprites/wave-clear-scroll.png` | 웨이브 클리어 시 한 번 재생하는 빈 양피지 두루마리. Unity용 투명 시트와 런타임 문구 좌표·타이밍 |
| [wave-notices/wave-progress](v1/wave-notices/wave-progress/README.md) · `tilemap/wave-progress.tmj`, `sprites/*.png` | 준비와 전투 화면의 상단 웨이브 진행줄. 보스 칸은 왕관 해골로 표시하며 일반 룬과 보스 표식에 각각 대기·현재·완료 상태를 둔다. |
| [wave-notices/rune-slot](v1/wave-notices/rune-slot/README.md) · `tilemap/rune-slot.tmj`, `sprites/*.png`, `icons/`, `motifs/` | 초원 웨이브 시작 때 효과 하나씩 공개하는 룬 슬롯. Tiled 조립 맵, 상태별 슬롯 스프라이트와 클래스별 24×24px 아이콘 |
| [wave-notices/burst-platform](v1/wave-notices/burst-platform/README.md) · `tilemap/burst-platform.tmj`, `sprites/*.png` | 웨이브 준비 중 손패 위의 목표 합계 HUD. 합계가 일치하면 칩이 목표선에 맞물리고, 초과하면 발판이 기울며 칩이 내려간다. |
| [앤티크 룰렛 외장](v1/hit-roulette/antique-cabinet/README.md) · `antique-cabinet.png` | 웨이브 준비 화면에서 숫자 릴과 레버 뒤에 놓는 130×85px 목재 외장. 룰렛과 함께 내려간다. |
| [hit-roulette](v1/hit-roulette/README.md) · `tilemap/*.tmj`, `sprites/*.png` | 룰렛을 쓰는 웨이브 준비 화면. 고정 합계 숫자, 이동하는 썸, 숫자·주문 릴, 레버, 웨이브 시작 UI와 전투 중 유지되는 획득 카드 패널 |
| [스테이지 획득 재화 HUD](v1/stage-reward-hud/README.md) · `tilemap/stage-reward-hud.tmj`, `sprites/{gold,gem,panel}.png` | 전투 왼쪽 상단 (6, 8)의 골드·젬 획득량. 바닥에 착지한 재화가 해당 아이콘에 도착할 때 수치를 갱신한다. [배치와 표시 타이밍](v1/stage-reward-hud/manifest.json) |
| 스테이지 획득 재화 HUD · `effects/{gold,gem}-effects.png`, `tilemap/reward-effects.tmj` | 골드와 젬이 드롭 생성점에 나타날 때, 착지 후 HUD로 움직이기 시작할 때, HUD 아이콘에 닿을 때 사용하는 1회 재생 이펙트. 행마다 24×24px 셀 5개를 40ms씩 표시한다. |

## 검토 이미지와 제작 자료

- [걷기 10프레임 정리](../work/wizard-walk-clean/README.md)는 이전 걷기 시트의 비교 GIF와 재생성 스크립트다.

- [전신 걷기 10프레임 시안](../work/wizard-walk-review/README.md)은 복원된 걷기와 팔·지팡이·망토가 보폭에 맞춰 움직이는 새 포즈를 비교하는 검토 자료다.

- [챕터 1 타이틀](../work/wizard-title-illustrated/chapter-01/README.md)은 초원에서 대도시로 향하는 여정과 지하 던전 입구를 담은 홈 화면 시안이다.

- [표지 마법사 스프라이트](../work/wizard-title-sprite/README.md)는 표지 주인공을 옮긴 32×32 정지 포즈 디자인 검토용이다.

- [마법사 일러스트 타이틀](../work/wizard-title-illustrated/README.md)은 새 주인공 일러스트와 산길 배경, 룬석 버튼의 조합을 확인하는 홈 화면 시안이다.

- `exports/v1/**/preview.*`, `result-preview.png`, `wave-preview.gif`는 사용 화면이나 재생을 확인하는 검토 이미지다.
- `work/button-review/`, `work/parchment-review/`의 이미지와 GIF는 카드, 버튼, 양피지 비교용이다.
- `work/card-sacrifice/`, `work/wave-notice-concepts/`의 이미지와 GIF는 동작 시안과 비교용이다. 채택본과 배치 정보는 위 v1 패키지에서 고른다.
- [산 배경과 오솔길 3종](../work/meadow-mountain-concepts/README.md)은 초원 전투 시작 화면용 교체 시안이다. 비교 이미지에는 기존 슬라임과 시작 화면 UI가 합성되어 있다.
- `sources/`의 이미지는 제작 원본, `references/`의 이미지는 참고와 출처 확인, `.local/`의 이미지는 로컬 이관·백업에 사용한다. 외부 자료를 사용할 때는 [출처와 사용 조건](../references/reference-components/출처와-라이선스/사용-조건-요약.md)을 먼저 확인한다.
