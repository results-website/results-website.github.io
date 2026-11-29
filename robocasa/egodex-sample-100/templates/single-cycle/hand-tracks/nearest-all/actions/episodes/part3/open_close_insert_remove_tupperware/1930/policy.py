import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up the container
    unresolved('carry', 'container', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · opens the lid of the container
    unresolved('operate_fixture', 'container', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · removes the lid from the container
    unresolved('carry', 'lid', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · places the lid on the green cloth
    unresolved('other', 'container', 'none', 'The named object has no unique matching mask track.')


perform()
