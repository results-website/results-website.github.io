import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'rake'
    target = 'sand bed'
    # Demonstration frames 0–26
    work = SurfaceMotion(target, source_half_extent=(0.0241, 0.0678))
    work.draw_stroke([(0.021, -0.061), (0.0241, -0.066), (0.004, -0.0128), (-0.0079, -0.023)])
    # Demonstration frames 52–185
    work.draw_stroke([(0.0097, 0.051), (0.0096, 0.0508), (-0.0127, 0.0261), (-0.0128, 0.0229), (0.0106, 0.0678)])
    # Demonstration frames 203–219
    work.draw_stroke([(-0.002, -0.0384), (-0.0241, -0.0296), (-0.0006, -0.0642)])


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
