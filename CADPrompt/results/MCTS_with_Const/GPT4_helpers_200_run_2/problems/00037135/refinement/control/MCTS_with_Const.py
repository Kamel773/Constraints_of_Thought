import cadquery as cq
import math
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]
wp = cq.Workplane("XY")
profile = wp.polyline(points).close()
solid = profile.extrude(0.1016)
global_scale = 7.38186180173805
# Use uniform scale
scaled = solid.val().scale(global_scale)
result = cq.Workplane("XY").newObject([scaled])
# First rotate -90 deg around X, then -90 deg around Z
result = result.rotate((0,0,0), (1,0,0), -90)
result = result.rotate((0,0,0), (0,0,1), -90)
result.val().exportStl("MCTS_with_Const.stl")
