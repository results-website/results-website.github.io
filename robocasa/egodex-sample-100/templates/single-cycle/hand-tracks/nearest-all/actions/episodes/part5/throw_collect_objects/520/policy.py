import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up rubber duck
    unresolved('carry', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · turns rubber duck
    unresolved('other', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · picks up marker
    unresolved('carry', 'marker', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · picks up blue ice cube tray
    unresolved('carry', 'blue ice cube tray', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · picks up lemon
    unresolved('carry', 'lemon', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · turns rubber duck
    unresolved('other', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 7 · turns rubber duck
    unresolved('other', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 8 · turns rubber duck
    unresolved('other', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 9 · picks up lemon
    unresolved('carry', 'lemon', 'none', 'The named object has no unique matching mask track.')

    # Phase 10 · turns lemon
    unresolved('other', 'lemon', 'none', 'The named object has no unique matching mask track.')

    # Phase 11 · picks up tube
    unresolved('carry', 'tube', 'none', 'The named object has no unique matching mask track.')

    # Phase 12 · squeezes tube
    unresolved('use_tool', 'tube', 'none', 'The named object has no unique matching mask track.')

    # Phase 13 · turns rubber duck
    unresolved('other', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 14 · picks up rubber duck
    unresolved('carry', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 15 · lets go of rubber duck
    unresolved('other', 'none', 'none', 'The named object has no unique matching mask track.')


perform()
