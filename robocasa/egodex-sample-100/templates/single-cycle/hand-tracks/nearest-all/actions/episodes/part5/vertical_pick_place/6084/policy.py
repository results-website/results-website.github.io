import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · right hand picks up tissue from table
    unresolved('carry', 'tissue', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · right hand carries tissue to container and drops it inside
    unresolved('carry', 'tissue', 'container', 'The named object has no unique matching mask track.')


perform()
