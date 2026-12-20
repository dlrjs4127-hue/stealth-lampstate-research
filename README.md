# 고정식 야간 CCTV의 차량 등화 판정

고정식 ITS CCTV에서 차량 검출 후 점등 근거가 확인되는 범위를 살폈습니다. 아래 수치는 실제 무등화 차량 검출 성능이 아니라, 점등 단서를 찾은 결과입니다.

## 보고서

- [연구 초록 (PDF)](report/abstract.pdf)
- [최종보고서 공개 상세판 (PDF)](report/report-draft.pdf) · 기존 공유 주소 유지
- [최종보고서 25쪽 공개본 (PDF)](report/report-final-25p.pdf) · 2026-12-21 · 제출자 정보 제외
- [빈 영역 오발 수치 정정](results/prev_validate_summary.json): 과거 결과 파일의 전체 오발 0건은 누적 누락입니다. 카메라별 저장값을 합산하면 v1은 1,249/5,709, F는 178/5,709입니다.
- 4모델 합의 라벨 집계 정정: 초기 196건 표는 라벨 인덱스가 카메라별로 복제된 계산이었습니다. 81건 원자료 기준 3표 이상 합의 26건 중 26건(정밀도 1.000)입니다. 자세한 내용은 [25쪽 공개본](report/report-final-25p.pdf) 부록 D에 있습니다.

## 실험 자료

| 확인하고 싶은 것 | 파일 |
|---|---|
| 차량 검출 후 후보 픽셀로 판정하는 방법 | [규칙 G 구현](src/rule_G.py) · [야간 비교](src/rule_G_night.py) |
| 규칙 F와 G가 같은 527장에서 어떻게 달랐는지 | [야간 수치](results/rule_G_night.json) |
| 다른 촬영분과 합성 통제쌍에서 재확인한 결과 | [검증 수치](results/rule_G.json) |
| 픽셀 개수 3개를 선택한 이유 | [코드](src/k_sweep.py) · [집계](results/k_sweep.json) |
| 차체 색 대비 조건을 채택하지 않은 이유 | [코드](src/hue_gate.py) · [집계](results/hue_gate.json) |
| 검출 상자 크기·위치 변경이 결과에 미친 영향 | [확장 집계](results/box_grid.json) · [확장 코드](src/box_grid.py) · [이동 집계](results/box_shift.json) · [이동 코드](src/box_shift.py) |
| 1080p 및 연속 프레임 비교 | [코드](src/cctv1080_temporal.py) · [1080p 집계](results/cctv1080_temporal.json) |
| 상자 폭별 관측과 CPU 속도 참고 | [폭별 집계](results/prev_size_buckets.json) · [CPU 환경 측정](results/cpu_latency.json) |
| 이전 ITS 전체 집계를 계산한 코드 | [정정한 집계 원본 코드](src/prev_validate.py) |
| 가설별 결과를 한눈에 비교 | [가설별 컬러 그래프](figures/fig_hypothesis_trials.png) · [문턱 컬러 그래프](figures/fig_threshold_tradeoff.png) |

## 결과 해석

- 야간 평가에서 F 대비 G의 점등 근거율은 53.2%에서 74.9%로 높아졌습니다. 같은 빈 영역에서 잘못 잡힌 점등 근거는 57건에서 82건으로 늘었습니다.
- 통제쌍의 점등 재현율은 73.3%에서 91.7%로 높아졌습니다. 이는 합성 통제 조건의 결과입니다.
- 실제 ITS 관측에서는 미점등이 확인된 차량이 없었습니다. 실제 미점등 재현율은 계산할 수 없습니다.

## 검산과 재현 범위

- [카메라명을 제거한 오발 집계](results/prev_validate_camera_counts.json)는 [검산 스크립트](src/reconcile_audit_totals.py)로 확인할 수 있습니다. 저장소에서 `python src/reconcile_audit_totals.py`를 실행하면 되며, 영상이나 외부 패키지가 필요 없습니다.
- [실험별 표본 정의와 정정 기록](docs/experiment-notes.md)을 함께 남겼습니다.
- 실험 스크립트의 로컬 절대경로는 저장소 상대경로로 바꿨습니다. 관측 영상이 필요한 실험은 직접 접근 권한이 있는 데이터와 모델을 준비해야 합니다.


Python, NumPy, OpenCV, Ultralytics를 사용했습니다. 기존 실험 코드는 원래 평가 환경의 데이터 및 가중치 경로를 전제로 합니다. 원본을 공개하지 않으므로 기존 측정값은 JSON에서 검토할 수 있지만, 공개 자료만으로 동일한 실험을 다시 실행할 수는 없습니다.

원본 CCTV 영상, 제3자 영상, 식별 가능 정보, 제출자 정보가 들어간 보고서, 모델 가중치, API 키는 공개 자료에 포함하지 않습니다.
