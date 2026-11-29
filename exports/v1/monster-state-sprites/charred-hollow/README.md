# 검게 탄 빈 고목

[전투 상태 전환 GIF](preview.gif) · [상위 애니메이션 매니페스트](../animation.json) · [골격 키](skeleton-poses.json) · [상태 전환](state-flow.json)

몸통과 뿌리에 붉은색·보라색·올리브색 버섯이 붙은 보스다. 왼쪽 앞을 향하는 64×64px 투명 셀, 발 피벗 (32, 56), 32 PPU를 사용한다. 몸체는 배율 1, 공용 발밑 그림자는 배율 2로 표시한다.

| 상태 | 프레임 | 재생 |
| --- | ---: | --- |
| [대기](charred_hollow_idle.png) | 5 | 720ms 반복 |
| [전진](charred_hollow_advance.png) | 10 | 560ms 반복 |
| [공격 준비](charred_hollow_charge.png) | 14 | 560ms 1회 |
| [치켜들고 할퀴기](charred_hollow_attack.png) | 9 | 680ms 1회, 키 사이 보간 끔 |
| [피격](charred_hollow_hurt.png) | 5 | 200ms 1회 |
| [사망](charred_hollow_death_burst.png) | 16 | 공용 보스 사망 이펙트 480ms 1회 |

할퀴기는 공격 시작 90ms부터 팔을 높이 든 자세를 200ms 동안 유지한다. 290ms부터 30ms 동안 가지를 길게 뻗고, 320ms의 다섯 번째 프레임에서 아래로 할퀸다. 그때 손끝은 발 피벗에서 왼쪽 50px, 위 24px에 있다. 이 좌표는 공격 자세 검수에 쓰며 실제 피해 판정과 이동은 게임에서 처리한다.

몸 PNG는 대응 `.sprite.json`과 함께 가져온다. [공격 팔 확장 시트](charred_hollow_attack_arm_extension.json)는 112×80px, 8열, 피벗 (72, 64)이다. 몸체의 64px 셀 바깥 픽셀만 담는다. 몸체와 같은 월드 발 좌표, 프레임 번호, 재생 시간, 방향을 적용하고 투명 프레임도 재생한다. 두 텍스처 모두 Point 필터와 32 PPU를 쓴다.

전진 위치는 런타임에서 이동시키며 상태 전환 조건은 [상태 전환 JSON](state-flow.json)에 있다. 사망 시에는 [공용 보스 프로필](../death-burst/README.md)로 직전 몸체와 팔 확장을 합친 실루엣을 사용한다. 동봉한 사망 시트는 대기 자세를 사용한 참고용이다. 피격 순간과 접촉 순간의 섬광은 GIF에서 확인할 수 있다.
