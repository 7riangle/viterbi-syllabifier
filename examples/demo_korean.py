import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from src.korean.syllabifier_ko import build_korean_hmm, syllabify_korean_word, STATES
from src.korean.hangul_utils import decompose_word
from src.common.plotting import plot_viterbi_heatmap

def main():
    word = "한국말"
    jamo_seq = decompose_word(word)
    hmm = build_korean_hmm(jamo_inventory=jamo_seq)

    best_path, dp = hmm.viterbi(jamo_seq)

    print("Word:", word)
    print("Jamo:", jamo_seq)
    print("States:", best_path)

    plot_viterbi_heatmap(
        dp,
        states=STATES,
        obs_seq=jamo_seq,
        best_path=best_path,
        title="Korean ONC decoding"
    )

if __name__ == "__main__":
    main()
