# 초원 야생 동물 몬스터

[게임 배율 재생 GIF](preview.gif) · [골격 비교 GIF](skeleton-preview.gif) · [상태 매니페스트](../animation.json)

돌엄니 멧돼지, 갈기늑대, 붉은꼬리 여우를 초원 일반 몬스터로 사용한다. 왼쪽 앞 방향, 투명 배경, 32×32px 셀과 32 PPU를 사용한다. 좌상단 기준 피벗은 (16, 28), Unity 정규화 발 피벗은 (0.5, 0.125)다.

| 상태 | 종당 프레임 | 재생 시간 | 재생 |
| --- | ---: | ---: | --- |
| 대기 idle | 3 | 690ms | 반복 |
| 전진 advance | 8 | 540ms | 반복 |
| 돌진 charge | 8 | 215ms | 반복 |
| 공격 attack | 6 | 510ms | 1회 |
| 피격 hurt | 4 | 100ms | 1회 |
| 사망 dead | 4 | 150ms | 1회 |

멧돼지는 땅을 긁은 뒤 엄니를 밀어 넣고, 늑대는 울부짖은 뒤 물며, 여우는 몸을 뒤로 당겼다가 뛰어든다. 공격의 네 번째 프레임(275ms)이 시각적 타격 시점이다. 좌상단 기준 공격 접점과 상태별 프레임 지속 시간은 매니페스트에 기록했다. 게임 이동과 피해 판정은 런타임이 처리한다.

| 몬스터 | Unity 시트 | 프레임별 골격 |
| --- | --- | --- |
| 돌엄니 멧돼지 | [boar](boar/) | [관절 좌표와 접지](boar/skeleton-poses.json) |
| 갈기늑대 | [wolf](wolf/) | [관절 좌표와 접지](wolf/skeleton-poses.json) |
| 붉은꼬리 여우 | [fox](fox/) | [관절 좌표와 접지](fox/skeleton-poses.json) |

[공통 네 발 골격](quadruped-rig.json)에 어깨·척추·골반, 목·주둥이, 꼬리와 네 다리의 관절 순서를 정의했다. 걷기와 질주의 발 디딤 순서를 공유하며 체형별로 보폭과 몸 높이를 조정했다. 같은 폴더의 상태별 몸 시트와 분할 JSON을 함께 가져온다. 이름이 _skeleton.png로 끝나는 4배 시트와 관절 좌표는 제작과 검수에 사용한다.

공용 발밑 그림자는 지면 피벗에 고정하고, 매니페스트의 종별 shadow_display_scale로 크기를 맞춘다. GIF의 그림자와 이동 거리는 화면 검토용이다.

보행 자료는 마이브리지의 실제 돼지·개 연속사진과 네발동물 운동학을 참고했다. 여우의 도약은 붉은여우 사냥 관찰을 참고했다. [돼지 판 675](https://wellcomecollection.org/works/tzpr98uk) · [개 판 710](https://wellcomecollection.org/works/dwhs639n) · [네발동물 보행](https://pmc.ncbi.nlm.nih.gov/articles/PMC6257815/) · [붉은여우의 도약](https://pmc.ncbi.nlm.nih.gov/articles/PMC3097881/)
