from typing import List
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams, font_manager

for fname in ["AppleGothic", "NanumGothic", "Malgun Gothic", "Dejavu Sans"]:
    if any(f.name == fname for f in font_manager.fontManager.ttflist):
        rcParams["font.family"] = fname
        break

rcParams["axes.unicode_minus"] = False

NEG_INF = -1e9  # viterbi.py에서 쓰는 값과 맞춰주면 더 깔끔

def plot_viterbi_heatmap(
    dp: List[List[float]],
    states: List[str],
    obs_seq: List[str],
    best_path: List[str],
    title: str = "Viterbi decoding lattice",
):
    if not dp:
        raise ValueError("Empty DP table")

    dp_arr = np.array(dp, dtype=float)  # shape: (num_states, T)

    # NEG_INF(사실상 log(0))인 칸은 마스킹해서 색 스케일에서 제외
    mask = dp_arr <= NEG_INF / 2  # -1e9보다 훨씬 작은 값만 마스크
    dp_masked = np.ma.masked_where(mask, dp_arr)

    # 유효값 범위로 vmin/vmax 설정
    vmin = dp_masked.min()
    vmax = dp_masked.max()

    plt.figure(figsize=(1.2 * len(obs_seq), 4))
    im = plt.imshow(
        dp_masked,
        aspect='auto',
        interpolation='nearest',
        vmin=vmin,
        vmax=vmax,
    )
    plt.colorbar(im, label='Log-score')

    plt.yticks(range(len(states)), states)
    plt.xticks(range(len(obs_seq)), obs_seq, rotation=45)

    # 최적 경로 찍기
    for t, state_label in enumerate(best_path):
        i = states.index(state_label)
        plt.scatter(t, i, marker='o')

    plt.xlabel("Position in phoneme sequence")
    plt.ylabel("State")
    plt.title(title)
    plt.tight_layout()
    plt.show()