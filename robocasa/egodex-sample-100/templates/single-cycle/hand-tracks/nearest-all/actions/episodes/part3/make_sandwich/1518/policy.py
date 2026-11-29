import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up bread slice and places it on the green plate
    unresolved('carry', 'bread slice', 'plate', 'The named object has no unique matching mask track.')

    # Phase 2 · places lettuce leaf on top of the bread slice
    unresolved('carry', 'lettuce leaf', 'sandwich', 'The named object has no unique matching mask track.')

    # Phase 3 · places cheese slice on top of the lettuce leaf
    unresolved('carry', 'cheese slice', 'sandwich', 'The named object has no unique matching mask track.')

    # Phase 4 · places tomato slices on top of the cheese slice
    unresolved('carry', 'tomato slices', 'sandwich', 'The named object has no unique matching mask track.')

    # Phase 5 · places ham slice on top of the tomato slices
    unresolved('carry', 'ham slice', 'sandwich', 'The named object has no unique matching mask track.')

    # Phase 6 · places egg slice on top of the ham slice
    unresolved('carry', 'egg slice', 'sandwich', 'The named object has no unique matching mask track.')

    # Phase 7 · places second bread slice on top to complete the sandwich
    unresolved('carry', 'bread slice', 'sandwich', 'The named object has no unique matching mask track.')


perform()
