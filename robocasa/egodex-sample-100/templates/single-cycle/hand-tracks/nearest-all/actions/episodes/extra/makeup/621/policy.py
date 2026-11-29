import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_brush_1 = 'nearest'

    # Phase 1 · picks up brush and begins to apply makeup to doll's face
    unresolved('use_tool', 'brush', "doll's face", 'The tool’s effect on its target is unmeasured.')

    # Phase 2 · continues applying makeup to doll's face with brush
    unresolved('use_tool', 'brush', "doll's face", 'The tool’s effect on its target is unmeasured.')


perform()
