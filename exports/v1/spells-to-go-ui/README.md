# 주문 넣고 갑니다 · Unity UI 타일

깎은 호두색 나무와 회청색 조약돌에 주문 카드의 황동색 테두리와 양피지를 접목했다. 프레임 한 장은 36×36px이고, 모서리·변·중앙이 각각 12×12px이다. 모든 스프라이트는 텍스트가 없는 투명 PNG다.

| 스프라이트 | 용도 |
|---|---|
| `panel` | 인벤토리, 보상, 확인창 외곽 |
| `dialogue`, `speaker-scroll`, `dialogue-next` | 나무틀 양피지 대화창 본체, 높이 34px의 말린 양피지 화자 이름표, 다음 대사 표시 |
| `dialogue-tail` | 말풍선 형태로 배치할 때 본체 뒤에 겹치는 꼬리 |
| `nameplate` | 남색 보조 프레임 |
| `spell-clasp`, `panel-crest` | 이름판용 주문 문양, 패널 중앙 위쪽에 붙이는 장식 |
| `button-normal`, `button-highlighted`, `button-pressed`, `button-disabled` | 같은 크기의 버튼 상태 4종 |
| [`sacrifice-icon`](package/Assets/SpellsToGo/UI/Sprites/sacrifice-icon.png) | 웨이브 준비의 희생 버튼 중앙에 겹치는 26×26px 아이콘. `Image Type → Simple`, `Raycast Target → Off` |
| [`player-power-icon`](package/Assets/SpellsToGo/UI/Sprites/player-power-icon.png) | 상단 내 화력 값 왼쪽에 표시하는 24×24px 교차검 |
| [`wave-power-icon`](package/Assets/SpellsToGo/UI/Sprites/wave-power-icon.png) | 상단 웨이브 필요 화력 값 왼쪽에 표시하는 24×24px 해골과 교차검 |
| `inventory-slot-normal`, `inventory-slot-selected`, `inventory-slot-locked` | 24×24px 인벤토리 슬롯 3종 |
| `inventory-potion`, `inventory-rune`, `inventory-scroll` | 슬롯 가운데에 겹치는 18×18px 아이템 아이콘 |
| [`shield-icon`](package/Assets/SpellsToGo/UI/Sprites/shield-icon.png) | 방어 관련 숫자나 라벨 왼쪽에 세로 중앙을 맞춰 배치하는 24×24px 파란 방패. `Image Type → Simple`, `Raycast Target → Off` |

## Unity Canvas에 적용

1. `package/Assets/SpellsToGo` 폴더를 Unity 프로젝트의 `Assets` 안에 복사한다. PNG와 함께 들어 있는 `.meta`가 32 PPU, Point 필터, 무압축과 9슬라이스용 12px 경계를 설정한다. 기존 스프라이트의 GUID는 유지된다.
2. Canvas 아래에 **UI → Image**를 만들고 원하는 스프라이트를 Source Image에 넣는다. 본체, 이름판, 버튼에는 **Image Type → Sliced**, 꼬리와 장식에는 **Simple**을 선택한다. 모서리를 원본 픽셀 크기로 표시하려면 Canvas의 **Reference Pixels Per Unit**을 32로 맞춘다. 이 설정에서는 RectTransform의 너비와 높이를 각각 24 이상으로 둔다. 이전 버전의 작은 버튼은 높이를 확인한다.
3. `speaker-scroll`은 대화창 위쪽에 Sliced Image로 붙인다. 모바일 초원에서는 76×34px부터 시작하고, 이름 길이에 맞춰 가로폭을 조절한다. 양피지 위에는 진한 갈색 글씨를 가운데 그린다. 이름표, 텍스트, 다음 표시의 Raycast Target을 끈다. 말풍선 꼬리를 쓸 때는 본체 뒤에 5px 겹치고, 인벤토리 패널 장식은 패널 위쪽 가운데에 놓는다.
4. 버튼의 Target Graphic은 같은 Image로 지정하고 **Transition → Sprite Swap**을 선택한다. Normal은 Image의 Source Image에, Highlighted·Pressed·Disabled는 각 Sprite 슬롯에 넣는다. 키보드나 게임패드로 선택했을 때는 Highlighted를 Selected에도 연결한다.

## 타일 단위로 조립

`Reference/ui-tiles-12px.png`는 144×108px 시트다. 간격과 여백은 0px이며, 함께 제공하는 JSON의 행과 열은 좌상단 (0, 0)에서 센다. 각 3×3 블록의 네 모서리를 고정하고, 위아래 변은 가로로, 좌우 변은 세로로, 가운데는 양 방향으로 반복해 박스를 조립할 수 있다. Unity의 일반 Canvas에서는 위의 개별 9슬라이스 스프라이트를 쓴다.

인벤토리 슬롯과 아이콘은 `Image Type → Simple`로 배치한다.

빌드는 이름표 높이 34px에서 너비 48px·76px·112px의 모서리를 확인한다.

## 캐릭터 대화창

160×352 논리 픽셀 모바일 화면에서 본체는 (8, 165)에 144×57px, 화자 이름표는 (33, 142)에 76×34px로 배치한다. 좌표 원점은 좌상단이다. 화자 이름은 12px 크기로 가운데에, 대사는 11px 크기로 왼쪽에 맞춰 그린다. 대사가 모두 표시되면 (132, 208)에 7×5px의 `dialogue-next`를 Simple Image로 켜고, 다음 대사를 표시하기 시작하거나 대화가 닫히면 끈다. [배치 매니페스트](package/dialogue.json) · [초원 적용 예시](dialogue-preview.png)

## 화력 표시

두 아이콘은 `shield-icon`과 함께 24×24px 캔버스의 (1, 1)부터 22×22px 영역을 채우므로, 같은 RectTransform 크기로 두면 화면에서 같은 크기로 보인다. 각 화력 값 왼쪽에 세로 중앙을 맞춰 배치한다. 작전과 전투 중에 해당 화력 표시와 함께 켜고, 값은 게임 UI에서 그린다. 아이콘은 `Image Type → Simple`, `Preserve Aspect → On`, `Raycast Target → Off`를 사용한다. 각각의 `.meta`에 Point 필터, 무압축, 32 PPU, 가운데 피벗을 설정했다.

## 안내용 나무틀 양피지

[`NoticeParchment.png`](package/Assets/SpellsToGo/UI/Sprites/NoticeParchment.png)는 v1 공용 안내 문구에 채택한 36×36px 투명 프레임이다. 왼쪽과 오른쪽에 두꺼운 나무판과 회청색 조약돌을 배치하고, 위아래는 얇은 나무 띠로 연결한다. Unity 패키지의 .meta에는 Sprite (2D and UI), Point 필터, 32 PPU, Full Rect와 네 방향 12px Border를 설정했다. Image Type을 Sliced로 두면 웨이브 예고, 선택 안내, 확인창의 길이에 맞게 가로·세로로 늘릴 수 있다. 문구는 중앙 정렬하고, 내용 길이가 달라지는 경우 텍스트 높이와 여백으로 프레임 높이를 정한다.
