import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'fingertip'
    target = 'piano keys'
    # Demonstration frames 9–15
    work = SurfaceMotion(target, source_half_extent=(0.0085, 0.0071))
    work.press_at(0.0052, 0.0065)
    # Demonstration frames 49–55
    work.press_at(0.0017, 0.0043)
    # Demonstration frames 138–144
    work.press_at(-0.0014, -0.0071)
    # Demonstration frames 179–185
    work.press_at(-0.0085, -0.003)
    # Demonstration frames 200–206
    work.press_at(-0.0069, -0.0015)
    # Demonstration frames 271–277
    work.press_at(0.0014, 0.0015)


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
