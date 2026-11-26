# 확장 전투 주문 4종

[배치·타이밍 매니페스트](manifest.json) · [허용색 팔레트](palette.json)

| 주문 | 카드 아이콘 | 전투 이펙트 | 배치와 판정 |
| --- | --- | --- | --- |
| Frost Nova | [얼음 고리와 빙정](icons/frost-nova.png) | [팽창하는 냉기 파문](effects/frost-nova-nova.png) | 마법사 발 피벗에 고정해 인물 아래에서 480ms 재생합니다. 시작 160ms에 반경 48px에 냉기를 적용합니다. 타격 프레임의 지면 타원 반지름은 가로 48px, 세로 15px입니다. |
| Inferno | [전방 화염 줄기](icons/inferno.png) | [분출](effects/inferno-start.png) · [지속](effects/inferno-stream.png) · [잔불](effects/inferno-end.png) | 지팡이 끝에서 +X 방향으로 전방 60px, 최대 폭 26px까지 분사합니다. 분출 160ms, 지속 640ms, 잔불 240ms 순서입니다. 지속 구간에는 160ms마다 범위 안의 모든 적을 타격합니다. |
| Lightning | [갈래가 튀는 전기파](icons/lightning.png) | [직진 전기파](effects/lightning-flight.png) · [적중 스파크](effects/lightning-impact.png) | 지팡이 앞에서 +X 방향으로 발사해 관통한 적마다 한 번씩 타격합니다. 비행은 320ms 단위로 반복하고 적중점에서 스파크를 200ms 재생합니다. |
| Multi Magic Missile | [가는 푸른 화살 세 발](icons/multi-magic-missile.png) | [구체](effects/multi-magic-missile-cast.png) · [추출 빛줄기](effects/multi-magic-missile-strand.png) · [비행](effects/multi-magic-missile-flight.png) · [잔상](effects/multi-magic-missile-trail.png) · [적중](effects/multi-magic-missile-impact.png) | 마법사 뒤 15px에서 구체를 만들고 120ms부터 40ms 간격으로 기본 3발, 강화 4발을 발사합니다. 구체가 수축하면서 화살의 초기 빛줄기가 늘어납니다. 화살은 높이가 다른 포물선으로 여러 표적을 향합니다. |

## Unity 임포트와 표시

- 이펙트는 32 PPU, Point, 압축 없음, 25 FPS로 가져옵니다. 매니페스트의 `cell`, `pivotUnity`, `frames`를 사용해 왼쪽부터 자릅니다. `lastFrameTransparent`가 참인 시트는 마지막 투명 셀까지 재생합니다.
- 매니페스트에서 `icon`과 각 클립의 `file`은 이 패키지 기준입니다. `frameFromExportsV1`은 `exports/v1/` 기준입니다.
- 효과 시작은 마법사 시전 시작 후 100ms입니다. 표의 타격·발사 시간은 각 효과의 시작을 기준으로 합니다.
- 멀티 미사일의 빛줄기는 처음 160ms 동안 시작점을 구체에 고정하고, 로컬 +X 방향의 원래 길이 27px를 화살 위치까지 늘립니다. 비행 시트는 진행 방향을 따라 회전시키고 40ms마다 탄두 7px 뒤에 월드 고정 잔상을 놓습니다.
- 카드는 기존 원소별 44×64px 나무 프레임의 (8, 8)에 투명 28×26px 아이콘을 합성합니다. 주문명과 숫자는 게임 UI에서 표시합니다.
- 충돌·타격 판정과 표적 추적은 게임 로직에서 처리합니다.

초원 배경에서 이펙트 1배, 마법사 118%, 슬라임 75%로 검수했습니다. 최대 가시 폭과 높이는 노바 103×37px, 인페르노 65×26px, 라이트닝 39×22px, 멀티 미사일 한 발 20×9px입니다. 노바와 인페르노의 가시 크기에는 바깥 잔광이 포함됩니다.
