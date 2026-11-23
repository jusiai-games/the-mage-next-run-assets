# 웨이브 클리어 두루마리 v1

[전투 화면 미리보기](preview.gif) · [Tiled 맵](tilemap/wave-clear.tmj) · [투명 스프라이트 시트](sprites/wave-clear-scroll.png) · [매니페스트](manifest.json)

웨이브를 클리어하면 빈 두루마리가 왼쪽에서 굴러와 펼쳐지고, 잠시 머문 뒤 오른쪽으로 다시 말려 나간다. 펼쳐진 동안 게임 UI가 양피지 위에 문구를 표시한다. [공용 양피지](../../spells-to-go-ui/package/Assets/SpellsToGo/UI/Sprites/NoticeParchment.png)의 종이색, 나무 띠와 회청색 조약돌을 사용한다.

## Tiled에서 확인

`tilemap/wave-clear.tmj`는 160×352px 화면에 8×8px 타일을 쓰는 정사영 맵이다. 맵을 열면 펼친 상태가 보인다. 동작을 확인하려면 **두루마리 · 펼친 상태** 레이어를 끄고 **두루마리 · 반복 재생 미리보기** 레이어를 켠다.

**들꽃 언덕 배치 참고** 그룹을 끄면 알림 타일만 보인다. **런타임 배치 기준** 레이어에는 원본 프레임 범위, 중심점과 문구 영역이 들어 있다. 편집기에서 맵을 열 때 `tilemap/`의 맵, 타일셋과 타일 PNG를 함께 두고 기존 `meadow-wave-mobile/` 패키지와의 상대 경로를 유지한다.

## Unity에서 재생

- `sprites/wave-clear-scroll.png`와 `.meta`를 함께 복사한다. Point 필터, 무압축, Full Rect, 셀 중앙 피벗과 32 PPU로 분할한 시트다.
- Canvas의 좌상단 기준 프레임 좌상단은 `(0, 68)`, 중앙 피벗 위치는 `(80, 96)`이다. 둘 다 160×352px 논리 화면 기준이다. UI Image를 Simple로 배치하고 Raycast Target을 끈다.
- 웨이브 클리어 이벤트에서 `wave_clear_scroll_00`부터 `wave_clear_scroll_45`까지 20fps로 한 번 재생한다. 첫 프레임과 마지막 프레임은 투명하며, 재생이 끝나면 알림을 숨긴다.
- 셀은 160×56px, 시트는 8열×6행이다. 좌상단부터 행 우선으로 읽으며 마지막 두 셀은 여백이다. 프레임당 50ms, 전체 2,300ms다.
- 게임 UI는 `textOverlay` 기준으로 문구를 가운데 정렬한다. 화면 좌상단 기준 문구 영역은 `(23, 86)`의 114×20px이고, 800ms부터 1,600ms 직전까지 표시한다.
