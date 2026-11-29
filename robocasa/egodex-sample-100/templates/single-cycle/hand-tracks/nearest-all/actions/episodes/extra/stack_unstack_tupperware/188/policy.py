import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up top container
    unresolved('other', 'containers', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · places container on shelf
    unresolved('carry', 'container', 'shelf', 'The named object has no unique matching mask track.')

    # Phase 3 · picks up bottom container
    unresolved('other', 'containers', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · places container on shelf
    unresolved('carry', 'container', 'shelf', 'The named object has no unique matching mask track.')


perform()
