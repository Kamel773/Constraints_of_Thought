import cadquery as cq
import math
base = 1.5
height = 0.73113
depth = 0.00472
pt1 = (-base / 2, -height / 2)
pt2 = (base / 2, -height / 2)
pt3 = (0.4, height / 2)
triangle = cq.Workplane('XY').polyline([pt1, pt2, pt3, pt1]).close()
result = triangle.extrude(depth, both=True)
import numpy as np

def dist(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))
measured_base = dist(pt1, pt2)
pass
result.val().exportStl('MCTS_with_Const.stl')
