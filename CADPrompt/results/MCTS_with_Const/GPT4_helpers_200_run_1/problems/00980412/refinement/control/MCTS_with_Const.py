import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
frame_width = 0.005
# Outer triangle points (right-angled at (0,0))
outer_points = [
    (0, 0),
    (base, 0),
    (0, height)
]
# Calculate offset for inner triangle
if frame_width*2 >= min(base, height):
    raise ValueError('Frame width too large for given triangle dimensions')
# Inner triangle points (offset inward by frame_width)
from math import hypot
# Direction vectors
dx = base
hy = height
len_base = base
len_height = height
# Find third point (other than (0,0), (base,0)): (0,height)
# Offset vectors
# For (0,0) corner, bisector points along (1,1), normalize, scale by frame_width
import numpy as np
def offset_point(p, dir1, dir2, offset):
    v1 = np.array(dir1)
    v2 = np.array(dir2)
    nv1 = v1 / np.linalg.norm(v1)
    nv2 = v2 / np.linalg.norm(v2)
    bisector = nv1 + nv2
    bisector = bisector / np.linalg.norm(bisector)
    return tuple(np.array(p) + offset / np.dot(bisector, nv1) * bisector)
# (0,0): direction to (base,0) is (base,0), to (0,height) is (0,height)
inner_p0 = offset_point((0,0), (base,0), (0,height), frame_width)
# (base,0): direction to (0,0) is (-base,0), to (0,height) is (-base,height)
inner_p1 = offset_point((base,0), (-base,0), (-base,height), frame_width)
# (0,height): direction to (0,0) is (0,-height), to (base,0) is (base,-height)
inner_p2 = offset_point((0,height), (0,-height), (base,-height), frame_width)
# Make wires
wp = cq.Workplane('XY')
outer_wire = wp.polyline(outer_points + [outer_points[0]]).close().wires().val()
inner_wire = wp.polyline([inner_p0, inner_p1, inner_p2, inner_p0]).close().wires().val()
sketch = wp.newObject([outer_wire, inner_wire])
result = sketch.extrude(thickness)
result.val().exportStl("MCTS_with_Const.stl")
