import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · right hand picks up a die from the bed
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · right hand carries the die towards the brown curtain
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · right hand places the die on the brown curtain
    unresolved('other', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · right hand picks up the die from the brown curtain
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · right hand carries the die towards the bed
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · right hand places the die on the bed
    unresolved('other', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 7 · right hand picks up the die from the bed
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 8 · right hand carries the die towards the brown curtain
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 9 · right hand places the die on the brown curtain
    unresolved('other', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 10 · right hand picks up the die from the brown curtain
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 11 · right hand carries the die towards the bed
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 12 · right hand places the die on the bed
    unresolved('other', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 13 · right hand picks up the die from the bed
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 14 · right hand carries the die towards the brown curtain
    unresolved('carry', 'dice', 'none', 'The named object has no unique matching mask track.')

    # Phase 15 · right hand places the die on the brown curtain
    unresolved('other', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 16 · right hand picks up the die from the brown curtain
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 17 · right hand carries the die towards the bed
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 18 · right hand places the die on the bed
    unresolved('other', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 19 · right hand picks up the die from the bed
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 20 · right hand carries the die towards the brown curtain
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 21 · right hand places the die on the brown curtain
    unresolved('other', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 22 · right hand picks up the die from the brown curtain
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 23 · right hand carries the die towards the bed
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 24 · right hand places the die on the bed
    unresolved('other', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 25 · right hand picks up the die from the bed
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 26 · right hand carries the die towards the brown curtain
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 27 · right hand places the die on the brown curtain
    unresolved('other', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 28 · right hand picks up the die from the brown curtain
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 29 · right hand carries the die towards the bed
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 30 · right hand places the die on the bed
    unresolved('other', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 31 · right hand picks up the die from the bed
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 32 · right hand carries the die towards the brown curtain
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 33 · right hand places the die on the brown curtain
    unresolved('other', 'dice', 'none', 'The proposed phase falls outside the recording.')

    # Phase 34 · right hand picks up the die from the brown curtain
    unresolved('carry', 'dice', 'none', 'The proposed phase falls outside the recording.')
    raise RuntimeError('Video proposal is incomplete or malformed')


perform()
