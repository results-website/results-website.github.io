import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_remote_control_1 = 'nearest'

    # Phase 1 · picks up remote control from table
    unresolved('carry', 'remote control', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · places remote control inside bowl
    unresolved('other', 'remote control', 'bowl', 'The proposed effect has no grounded execution primitive.')


perform()
