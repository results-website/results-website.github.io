import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'fingertip'
    target = 'pop toy bubbles'
    # Demonstration frames 32–38
    work = SurfaceMotion(target, source_half_extent=(0.0351, 0.041))
    work.press_at(0.001, 0.0011)
    # Demonstration frames 45–51
    work.press_at(0.0067, -0.0147)
    # Demonstration frames 77–83
    work.press_at(0.0168, -0.0115)
    # Demonstration frames 93–99
    work.press_at(0.0124, -0.0013)
    # Demonstration frames 124–130
    work.press_at(0.0162, -0.0315)
    # Demonstration frames 180–186
    work.press_at(0.0023, -0.0011)
    # Demonstration frames 196–202
    work.press_at(-0.0078, 0.0209)
    # Demonstration frames 221–227
    work.press_at(-0.001, 0.0123)
    # Demonstration frames 243–249
    work.press_at(0.0055, -0.0026)
    # Demonstration frames 263–269
    work.press_at(0.0027, 0.0171)
    # Demonstration frames 296–302
    work.press_at(0.0026, 0.0068)
    # Demonstration frames 307–313
    work.press_at(0.0017, -0.0052)
    # Demonstration frames 327–333
    work.press_at(-0.0016, -0.0116)
    # Demonstration frames 344–350
    work.press_at(-0.0049, 0.0049)
    # Demonstration frames 361–367
    work.press_at(-0.0039, -0.0138)
    # Demonstration frames 408–414
    work.press_at(-0.0146, 0.0036)
    # Demonstration frames 426–432
    work.press_at(-0.0176, 0.0177)
    # Demonstration frames 461–467
    work.press_at(-0.0117, 0.0066)
    # Demonstration frames 516–522
    work.press_at(-0.0351, 0.041)
    # Demonstration frames 540–546
    work.press_at(-0.0026, -0.0065)


class SurfaceMotion:
    def __init__(self,label,source_half_extent):
        center,quat,size=get_object_pose(label,return_bbox_extent=True)
        self.axes=Rotation.from_quat(np.roll(quat,-1)).as_matrix()
        self.center=center+self.axes[:,2]*(size[2]/2)
        self.scale=min(1.,np.min(np.maximum(size[:2]/2-.008,.003)/np.maximum(source_half_extent,.003)))
        self.down=np.array([0.,1.,0.,0.])

    def move(self,x,y,z):
        goto_pose(self.center+self.axes@np.array([x*self.scale,y*self.scale,z]),self.down)

    def press_at(self,x,y):
        self.move(x,y,.018)
        self.move(x,y,-.008)
        self.move(x,y,.018)

    def draw_stroke(self,points):
        self.move(*points[0],.025)
        for x,y in points:
            self.move(x,y,-.002)
        self.move(*points[-1],.025)


perform()
