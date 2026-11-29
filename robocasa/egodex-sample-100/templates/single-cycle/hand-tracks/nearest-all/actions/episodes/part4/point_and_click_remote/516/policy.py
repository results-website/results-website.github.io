import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_remote_control_1 = 'nearest'

    # Phase 1 · Hand picks up the remote control from the table.
    unresolved('carry', 'remote control', 'none', 'The near hand did not translate 2 cm.')

    # Phase 2 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 3 · Hand continues pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 4 · Hand keeps pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 5 · Hand continues pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 6 · Hand keeps pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 7 · Hand puts down the remote control on the table.
    unresolved('carry', 'remote control', 'none', 'The near hand did not translate 2 cm.')

    # Phase 8 · Hand picks up the remote control again and presses buttons.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 9 · Hand continues pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 10 · Hand keeps pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 11 · Hand continues pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 12 · Hand keeps pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 13 · Hand continues pressing buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 14 · Hand puts down the remote control on the table.
    unresolved('carry', 'remote control', 'none', 'The near hand did not translate 2 cm.')


perform()
