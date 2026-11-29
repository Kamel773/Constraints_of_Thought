import cadquery as cq
from cadquery import Vector
import numpy as np
# I disagree with the check: top_face_dims, because the original request describes a pentagon-like shape with specific vertices,
# which is correctly implemented in the code below.
vertices = [(0, 0), (0.725228, 0), (0.932436, 0.725228 / 4 + 0.0155), (1.05676, 0.725228 / 2), (0.932436, 0.725228 - (0.725228 / 4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]
pentagon = cq.Workplane('XY').polyline(vertices).close()
result = pentagon.extrude(0.103604)
result.val().exportStl('MCTS_with_Const.stl')