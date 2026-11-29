# 스테이지 1~3 시작 화면

[비교 이미지](preview.png) · [배치 매니페스트](manifest.json)

전투 진입 후 사용할 산·언덕·전장 타일맵은 [모바일 전투 배경 패키지](../../meadow-wave-mobile/detailed/README.md)에 있다.

| 스테이지 | 원경과 길 | 미리보기 | Tiled 화면 |
| --- | --- | --- | --- |
| 1 들꽃 언덕 | 낮은 초록 능선, 작은 들꽃과 24px 흙길 | [PNG](stage-01/preview.png) | [맵](stage-01/stage-start.tmj) |
| 2 솔바람 고개 | 뾰족한 바위 능선, 소나무 숲과 20px 자갈길 | [PNG](stage-02/preview.png) | [맵](stage-02/stage-start.tmj) |
| 3 노을마루 | 저무는 해, 보랏빛 능선과 22px 흙길 | [PNG](stage-03/preview.png) | [맵](stage-03/stage-start.tmj) |

160×352px 카메라의 좌상단을 공통 원점으로 쓴다. 번호에 해당하는 폴더에서 레이어를 고른다.

1. `stage-far-loop.png` (160×352px)를 18.52px/s로 왼쪽으로 반복 스크롤한다. 원경을 따로 조립할 경우 `stage-mountains-loop.png` 위에 `stage-foothills-loop.png`를 같은 위치와 속도로 겹친다.
2. `stage-ground-loop.png` (320×352px)를 37.04px/s로 왼쪽으로 반복 스크롤한다. 두 레이어는 8.64초에 한 바퀴 돈다. 지면은 길을 포함한다. 별도 합성이 필요한 경우의 길 마스크는 `stage-path-strip.png`에 있다.
3. 공통 슬라임의 발 좌표는 (76, 232)다. [시트 재생 정보](../tilemap/stage-slime-hop.json)에 따라 32×32px 셀을 75% 표시 배율로 배치한다.
4. 빈 명판과 버튼이 포함된 `stage-start-foreground.png` (160×352px)를 맨 앞에 고정한다. 게임 UI에서 매니페스트의 `number`, `name`과 `runtime_text_anchors_px`를 사용해 문구를 표시한다.

버튼을 별도 UI로 배치할 때는 번호별 `stage-start-title.png`를 전경으로 쓰고, [빈 공통 전투 시작 버튼](button-battle-start.png)을 (34, 289)에 92×28px 크기로 놓는다. 버튼 문구도 게임 UI에서 표시한다.

`stage-start.tmj`에서 산·언덕 이미지 레이어와 풀밭·오솔길 타일 레이어를 편집한다. `terrain.tmj`는 지형 레이어만 담는다. 두 맵은 16×16px 타일 20열×22행과 같은 폴더의 `terrain-tiles.png`를 사용한다. 카메라에는 가로 10열이 보인다. 타일 재조립 결과를 풀밭과 길 원본 레이어와 비교했다. Unity 씬 연결과 실제 플레이 검수는 별도다.

## 스테이지 이동

왼쪽에는 [이전 화살표](stage-arrow-left.png)를 (8, 63)에, 오른쪽에는 [다음 화살표](stage-arrow-right.png)를 (133, 63)에 놓는다. 두 버튼은 19×19px이며 스테이지 이름 양옆에 화면 고정 UI로 표시한다.

화살촉은 단색과 1px 외곽선으로 그렸다. 게임에서는 Point 필터로 표시하고, 화면 배율을 바꿀 때는 정수 배율을 사용해 경계를 유지한다.

첫 스테이지에서는 이전 버튼을 숨긴다. 마지막 스테이지에서는 [다음 비활성 화살표](stage-arrow-right-disabled.png)를 같은 위치에 표시하고 입력을 끈다. 전투로 전환할 때 두 화살표를 스테이지 시작 화면과 함께 숨긴다.

## 인벤토리 탭

[기본 가죽 배낭](button-inventory.png)과 [비활성 가죽 배낭](button-inventory-disabled.png)은 31×25px 투명 PNG다. 스테이지 1~3 시작 화면의 왼쪽 가장자리 (0, 163)에 고정한다. 배낭 그림은 15×17px이며 두 상태의 중심과 실루엣은 같다.

전투 시작 전 인벤토리를 열 수 없는 동안에는 비활성 이미지를 표시하고 입력을 끈다. 전투로 전환할 때 탭을 스테이지 시작 화면과 함께 숨긴다.

## 상점 탭

두 상점은 스테이지 1~3에서 공통으로 사용한다. 각각 31×25px 투명 PNG이며, 아이콘은 탭 가운데에 정렬했다. 스크롤하는 배경 위에서 오른쪽 가장자리에 고정한다.

| 상점 | 기본 PNG | 비활성 PNG | 화면 좌상단 |
| --- | --- | --- | --- |
| 일반 상점 | [물약과 스킬 스크롤](button-shop.png) | [비활성](button-shop-disabled.png) | (129, 163) |
| 스킬 상점 | [마법책](button-skill-shop.png) | [비활성](button-skill-shop-disabled.png) | (129, 193) |

전투 시작 전 각 상점이 열릴 수 있으면 기본 이미지를 사용한다. 이용할 수 없으면 같은 위치에 비활성 이미지를 표시하고 버튼 입력을 끈다. 전투로 전환할 때 두 탭을 스테이지 시작 화면과 함께 숨긴다.

[상점 탭 Tiled 맵](shop-buttons.tmj)은 160×352px 화면에 올리는 UI 오버레이다. [타일셋](shop-buttons.tsj)과 PNG 네 장을 같은 폴더에 둔다. Tiled에서 각 상점의 기본·비활성 오브젝트 레이어 중 하나를 켜면 같은 위치에서 상태를 확인할 수 있다.
