import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · person opens the watch case
    unresolved('other', 'watch case', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · person removes the watch glass from the watch case
    unresolved('other', 'watch glass', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · person holds the watch glass
    unresolved('other', 'watch glass', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · person puts the watch glass on the table
    unresolved('other', 'watch glass', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · person moves the watch glass to the side
    unresolved('other', 'watch glass', 'none', 'The named object has no unique matching mask track.')


perform()
