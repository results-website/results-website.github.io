import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_tape_dispenser_1 = 'proposed-1'

    # Phase 1 · Person carries string across bed to right side.
    unresolved('carry', 'string', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Person carries string across bed to left side.
    unresolved('carry', 'string', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Person presses down on tape dispenser to dispense tape.
    unresolved('operate_fixture', 'tape dispenser', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 4 · Camera pans away from person's hands.
    unresolved('other', 'none', 'none', 'The named object has no unique matching mask track.')


perform()
