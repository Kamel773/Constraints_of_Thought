import cadquery as cq
import math
side = 0.929516
height = (math.sqrt(3)/2) * side
diam = 0.619677
radius = diam / 2
v0 = (0, 0)
v1 = (-(side/2), height)
v2 = ((side/2), height)
wp = cq.Workplane("XY")
triangle_face = wp.polyline([v0, v1, v2, v0]).close().face().workplane()
start_angle = math.pi
end_angle = 0
semicircle_pts = []
num_pts = 32
for i in range(num_pts + 1):
    theta = start_angle + (end_angle - start_angle) * i / num_pts
    x = v0[0] + radius * math.cos(theta)
    y = v0[1] + radius * math.sin(theta)
    semicircle_pts.append((x, y))
semicircle_wire = cq.Workplane("XY").polyline(semicircle_pts + [v0]).close().wire()
sketch = triangle_face.cut(semicircle_wire)
result = sketch.extrude(0.3)
result.val().exportStl("MCTS_with_Const.stl")