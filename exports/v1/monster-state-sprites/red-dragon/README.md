# 붉은 용

[상태별 프레임 비교](preview.png) · [전투 상태 전환 GIF](preview.gif) · [상위 애니메이션 매니페스트](../animation.json)

붉은 비늘, 연주황 날개막과 회색 뿔을 가진 대형 보스다. 왼쪽 앞을 향하는 96×96px 투명 셀, 발 피벗 (48, 84), Unity 정규화 피벗 (0.5, 0.125), 32 PPU를 사용한다. 일반 고블린 대비 3배 크기가 PNG에 적용되어 있으므로 몸체 Transform은 배율 1로 둔다. 공용 발밑 그림자는 배율 3으로 표시한다.

| 상태 | 프레임 | 재생 |
| --- | ---: | --- |
| [대기](red_dragon_idle.png) | 3 | 690ms 반복 |
| [전진](red_dragon_advance.png) | 8 | 540ms 반복 |
| [돌진](red_dragon_charge.png) | 8 | 215ms 반복. 목과 몸을 낮춰 달린다 |
| [물기](red_dragon_attack.png) | 6 | 510ms 1회 |
| [피격](red_dragon_hurt.png) | 4 | 100ms 1회 |
| [사망](red_dragon_dead.png) | 4 | 150ms 1회. 날개를 접으며 쓰러진다 |

물기는 고개를 들어 입을 벌린 뒤 목을 앞으로 뻗어 문다. 네 번째 프레임 시작 275ms에 이빨 끝이 셀 좌상단 기준 (2, 50), 발 피벗에서 왼쪽 46px, 위 34px에 온다. 이 좌표는 매니페스트 `attack_contact_px`에 있으며 공격 자세 검수에 쓴다. 피해 시점과 판정은 전투 로직을 따른다.

몸 PNG는 같은 이름의 `.sprite.json`과 함께 가져온다. 프레임별 재생 시간과 팔레트는 상위 매니페스트의 `red-dragon` 항목을 따른다. 사망 연출은 [공용 보스 프로필](../death-burst/README.md)을 사용한다.

GIF는 상태 전환을 확인하는 느린 검수용 재생이다. 실제 재생 시간과 다르며, GIF 프레임별 시간과 월드 발 좌표는 [preview-timing.json](preview-timing.json)에 있다.
