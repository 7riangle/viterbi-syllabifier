
"""Toy Korean ONC syllabifier using jamo and a tiny HMM.

This is intentionally very simple: Korean syllable structure is (C)V(C),
so we favour O->N->C patterns over others.
"""

from typing import List, Dict
from src.common.viterbi import ViterbiHMM, log
from .hangul_utils import decompose_word

STATES = ['O', 'N', 'C']


def _is_vowel_jamo(j: str) -> bool:
    # Very rough heuristic: Hangul Jungseong block
    return 0x1160 <= ord(j) <= 0x11A7


def _is_consonant_jamo(j: str) -> bool:
    # Rough: Hangul Choseong or Jongseong blocks
    code = ord(j)
    return (0x1100 <= code <= 0x115F) or (0x11A8 <= code <= 0x11FF)


def build_korean_hmm(jamo_inventory: List[str]) -> ViterbiHMM:
    start_logprob = {
        'O': log(0.9),
        'N': log(0.1),
        'C': log(0.0),
    }

    trans_logprob: Dict[str, Dict[str, float]] = {
        'O': {
            'N': log(0.9),
            'O': log(0.05),
            'C': log(0.05),
        },
        'N': {
            'C': log(0.7),
            'O': log(0.3),  # next syllable
            'N': log(0.0),
        },
        'C': {
            'O': log(0.9),  # next syllable
            'C': log(0.05),
            'N': log(0.05),
        },
    }

    emit_logprob: Dict[str, Dict[str, float]] = {s: {} for s in STATES}
    for j in jamo_inventory:
        if _is_vowel_jamo(j):
            emit_logprob['N'][j] = log(0.95)
            emit_logprob['O'][j] = log(0.05)
            emit_logprob['C'][j] = log(0.05)
        elif _is_consonant_jamo(j):
            emit_logprob['O'][j] = log(0.8)
            emit_logprob['C'][j] = log(0.8)
            emit_logprob['N'][j] = log(0.05)
        else:
            emit_logprob['O'][j] = log(0.01)
            emit_logprob['N'][j] = log(0.01)
            emit_logprob['C'][j] = log(0.01)

    return ViterbiHMM(
        states=STATES,
        start_logprob=start_logprob,
        trans_logprob=trans_logprob,
        emit_logprob=emit_logprob,
    )


def syllabify_korean_word(word: str, hmm: ViterbiHMM) -> List[str]:
    jamo_seq = decompose_word(word)
    best_states, _ = hmm.viterbi(jamo_seq)
    return best_states
