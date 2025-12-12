import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from src.english.syllabifier_en import build_english_onc_hmm, syllabify_phones, STATES
from src.common.plotting import plot_viterbi_heatmap

def main():
    phones = ['m', 'o', 's', 'e', 's'] #you can put phonemes that you want to parse
    hmm = build_english_onc_hmm(phoneme_inventory=phones)

    best_path, dp = hmm.viterbi(phones)

    print("Phones:", phones)
    print("ONC states:", best_path)

    plot_viterbi_heatmap(
        dp,
        states=STATES,
        obs_seq=phones,
        best_path=best_path,
        title="English ONC decoding"
    )

if __name__ == "__main__":
    main()
