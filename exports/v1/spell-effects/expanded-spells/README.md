# 확장 전투 주문 4종

[배치·타이밍 매니페스트](manifest.json) · [허용색 팔레트](palette.json)

| 주문 | 카드 아이콘 | 전투 이펙트 | 배치와 판정 |
| --- | --- | --- | --- |
| Frost Nova | [얼음 고리와 빙정](icons/frost-nova.png) | [지면 파문](effects/frost-nova-ground.png) · [후면 빙정](effects/frost-nova-rear.png) · [전면 빙정](effects/frost-nova-front.png) · [초원 재생](frost-nova-preview.gif) | 세 시트를 같은 마법사 발 피벗에 붙여 560ms 함께 재생합니다. 지면 파문은 인물 아래, 후면 빙정은 마법사 뒤, 전면 빙정은 마법사 앞에 그립니다. 시작 160ms에 가로 48px, 세로 20px 지면 타원 안의 적에게 냉기를 적용합니다. 시트에 원근이 들어 있으므로 별도 세로 배율은 쓰지 않습니다. |
| Inferno | [전방 화염 줄기](icons/inferno.png) | [용머리 불지팡이 전투 재생](dragon-inferno/preview.gif) | 마법사 발 오른쪽 24px에 불지팡이가 꽂힙니다. 용머리가 적 쪽으로 향하고, 입에서 화염을 뿜습니다. [시트와 배치](dragon-inferno/manifest.json) |
| Lightning | [갈래가 튀는 전기파](icons/lightning.png) | [직진 전기파](effects/lightning-flight.png) · [적중 스파크](effects/lightning-impact.png) | 지팡이 앞에서 +X 방향으로 발사해 관통한 적마다 한 번씩 타격합니다. 비행은 320ms 단위로 반복하고 적중점에서 스파크를 200ms 재생합니다. |
| Multi Magic Missile | [가는 푸른 화살 세 발](icons/multi-magic-missile.png) | [구체](effects/multi-magic-missile-cast.png) · [추출 빛줄기](effects/multi-magic-missile-strand.png) · [비행](effects/multi-magic-missile-flight.png) · [잔상](effects/multi-magic-missile-trail.png) · [적중](effects/multi-magic-missile-impact.png) | 마법사 뒤 15px에서 구체를 만들고 120ms부터 40ms 간격으로 기본 3발, 강화 4발을 발사합니다. 구체가 수축하면서 화살의 초기 빛줄기가 늘어납니다. 화살은 높이가 다른 포물선으로 여러 표적을 향합니다. |

## 인페르노 용머리 불지팡이

확정된 강철 턱 디자인은 입을 닫아도 볼에서 아래턱 끝까지 붉은 비늘이 이어집니다. 마법사는 기존 오른쪽 시전 포즈를 사용합니다. 불지팡이 몸체와 착지 불티는 지면에 고정하고, 용머리는 지면 위 20px의 목 피벗에 붙입니다. [위 90°부터 아래 90°까지의 조준 시트](dragon-inferno/aim-180/manifest.json)는 머리 일곱 방향에 각각 입 닫힘, 열림, 분사, 잔불 네 포즈를 담습니다. [조준 전환 재생](dragon-inferno/aim-180/preview.gif)

조준 각도에 가장 가까운 머리 포즈를 골라 입 좌표에 화염 피벗을 붙입니다. 화염은 한 줄기이며 매니페스트의 수평 원본을 목표 각도로 회전해 표시합니다. 방향별 화염 시트를 그대로 쓸 때는 이미 적용된 각도로 표시합니다. 위쪽 화염은 용머리 뒤, 아래쪽 화염은 앞에 그립니다. 실시간 표적 선택과 타격은 게임에서 연결합니다.

## Unity 임포트와 표시

- 이펙트는 32 PPU, Point, 압축 없음, 25 FPS로 가져옵니다. 매니페스트의 `cell`, `pivotUnity`, `frames`를 사용해 왼쪽부터 자릅니다. `lastFrameTransparent`가 참인 시트는 마지막 투명 셀까지 재생합니다.
- 매니페스트에서 `icon`과 각 클립의 `file`은 이 패키지 기준입니다. `frameFromExportsV1`은 `exports/v1/` 기준입니다.
- 효과 시작은 마법사 시전 시작 후 100ms입니다. 표의 타격·발사 시간은 각 효과의 시작을 기준으로 합니다.
- 멀티 미사일의 빛줄기는 처음 160ms 동안 시작점을 구체에 고정하고, 로컬 +X 방향의 원래 길이 27px를 화살 위치까지 늘립니다. 비행 시트는 진행 방향을 따라 회전시키고 40ms마다 탄두 7px 뒤에 월드 고정 잔상을 놓습니다.
- 카드는 기존 원소별 44×64px 나무 프레임의 (8, 8)에 투명 28×26px 아이콘을 합성합니다. 주문명과 숫자는 게임 UI에서 표시합니다.
- 충돌·타격 판정과 표적 추적은 게임 로직에서 처리합니다.

초원 배경에서 이펙트 1배, 마법사 118%, 슬라임 75%로 검수했습니다. 최대 가시 폭과 높이는 노바 103×58px(빙정 포함), 인페르노 65×26px, 라이트닝 39×22px, 멀티 미사일 한 발 20×9px입니다. 노바와 인페르노의 가시 크기에는 바깥 잔광이 포함됩니다.
