import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    # Maintain supporting contact during manipulation.
    edge, _, _ = get_object_pose("clear edge of " + 'paper', return_bbox_extent=True)
    down = np.array([0., 1., 0., 0.])
    close_gripper_arm0()
    goto_pose_arm0(edge, down, z_approach=0.035)

    tool = 'pencil'
    target = 'paper'
    # Demonstration frames 0–160
    work = SurfaceMotion(target, source_half_extent=(0.1377, 0.1246))
    work.draw_stroke([(0.1263, 0.1087), (0.1204, 0.1243), (0.1339, 0.1093), (0.1239, 0.1232), (0.1377, 0.1132), (0.1308, 0.1246), (0.1368, 0.1084)])
    # Demonstration frames 181–201
    work.draw_stroke([(-0.0267, -0.0693), (-0.0604, -0.1121), (-0.0672, -0.1109), (-0.0821, -0.086)])
    # Demonstration frames 208–220
    work.draw_stroke([(-0.1302, 0.0423), (-0.1377, 0.0557), (-0.1233, 0.0343)])
    # Demonstration frames 226–238
    work.draw_stroke([(-0.0807, -0.0864), (-0.0725, -0.1216), (-0.0369, -0.1173)])
    # Demonstration frames 253–299
    work.draw_stroke([(0.0785, -0.047), (0.0836, -0.0379), (0.0833, -0.0634), (0.0803, -0.0639)])


    # Release after the working hand finishes.
    goto_pose_arm0(edge + [0., 0., 0.04], down)


class SurfaceMotion:
    def __init__(self,label,source_half_extent):
        center,quat,size=get_object_pose(label,return_bbox_extent=True)
        self.axes=Rotation.from_quat(np.roll(quat,-1)).as_matrix()
        self.center=center+self.axes[:,2]*(size[2]/2)
        self.scale=min(1.,np.min(np.maximum(size[:2]/2-.008,.003)/np.maximum(source_half_extent,.003)))
        self.down=np.array([0.,1.,0.,0.])

    def move(self,x,y,z):
        goto_pose_arm1(self.center+self.axes@np.array([x*self.scale,y*self.scale,z]),self.down)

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
