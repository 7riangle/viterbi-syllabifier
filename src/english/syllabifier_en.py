# src/english/syllabifier_en.py

from typing import List, Dict
from src.common.viterbi import ViterbiHMM, log
from .phonology_en import is_vowel, is_consonant

STATES = ['O', 'N', 'C']

def build_english_onc_hmm(phoneme_inventory: List[str]) -> ViterbiHMM:
    # 시작 확률: O에서 시작 선호
    start_logprob = {
        'O': log(0.8),
        'N': log(0.2),   # syllabic consonant 같은 것 허용 여지
        'C': log(0.0),
    }

    # 전이 확률 (아주 대충, 나중에 튜닝 가능)
    trans_logprob: Dict[str, Dict[str, float]] = {
        'O': {
            'O': log(0.4),  # CC onsets
            'N': log(0.5),
            'C': log(0.1),
        },
        'N': {
            'C': log(0.7),
            'O': log(0.3),  # 새 음절 시작
            'N': log(0.0),
        },
        'C': {
            'C': log(0.4),
            'O': log(0.6),  # 새 음절 시작
            'N': log(0.0),
        },
    }

    # 방출 확률: O/C는 자음 선호, N은 모음 선호
    emit_logprob: Dict[str, Dict[str, float]] = {s: {} for s in STATES}
    for ph in phoneme_inventory:
        if is_vowel(ph):
            emit_logprob['N'][ph] = log(0.95)
            emit_logprob['O'][ph] = log(0.05)
            emit_logprob['C'][ph] = log(0.05)
        elif is_consonant(ph):
            emit_logprob['O'][ph] = log(0.8)
            emit_logprob['C'][ph] = log(0.8)
            emit_logprob['N'][ph] = log(0.05)
        else:
            # 미정의 phone은 거의 나오지 않는걸로
            emit_logprob['O'][ph] = log(0.01)
            emit_logprob['N'][ph] = log(0.01)
            emit_logprob['C'][ph] = log(0.01)

    return ViterbiHMM(
        states=STATES,
        start_logprob=start_logprob,
        trans_logprob=trans_logprob,
        emit_logprob=emit_logprob,
    )

def syllabify_phones(phones: List[str], hmm: ViterbiHMM) -> List[str]:
    """
    phones: e.g. ['S', 'T', 'R', 'AE', 'N', 'T']
    returns: e.g. ['O', 'O', 'O', 'N', 'C', 'C']
    """
    states, _ = hmm.viterbi(phones)
    return states
