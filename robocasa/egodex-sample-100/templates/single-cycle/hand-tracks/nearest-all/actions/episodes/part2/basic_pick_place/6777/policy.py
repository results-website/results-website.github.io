import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Hand reaches towards pink donut, then moves away without touching it.
    unresolved('other', 'pink donut', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Hand picks up green block.
    unresolved('other', 'green block', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Hand places green block onto white spatula.
    unresolved('use_tool', 'green block', 'white spatula', 'The named object has no unique matching mask track.')

    # Phase 4 · Hand reaches towards pink donut again, then stops.
    unresolved('other', 'pink donut', 'none', 'The named object has no unique matching mask track.')


perform()
