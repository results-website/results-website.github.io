import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_roller_1 = 'nearest'

    # Phase 1 · rolls roller over t-shirt surface
    unresolved('roll', 'roller', 't-shirt', 'A change in ball direction lacks an unambiguous near hand at departure.')


perform()
