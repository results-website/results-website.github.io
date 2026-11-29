import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_lego_block_1 = 'nearest'

    # Phase 1 · hands reach towards stack of lego blocks
    unresolved('other', 'lego block', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · hands pull apart top two lego blocks
    unresolved('other', 'lego block', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · hands place green lego block on table
    unresolved('other', 'lego block', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · hands place yellow lego block on table
    unresolved('other', 'lego block', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · hands disassemble blue and white lego blocks
    unresolved('other', 'lego block', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 6 · hands place blue lego block on table
    unresolved('other', 'lego block', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 7 · hands place green lego block on table
    unresolved('other', 'lego block', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
