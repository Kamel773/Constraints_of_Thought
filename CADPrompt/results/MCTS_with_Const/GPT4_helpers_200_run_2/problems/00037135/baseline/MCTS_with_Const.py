import cadquery as cq
import math
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]
wp = cq.Workplane("XY")
profile = wp.polyline(points).close()
solid = profile.extrude(0.1016)
global_scale = 7.38186180173805
# Use 1 argument for uniform scale
scaled = solid.val().scale(global_scale)
# Bring back to Workplane for rotate
result = cq.Workplane("XY").newObject([scaled])
result = result.rotate((0,0,0), (1,0,0), -90).rotate((0,0,0), (0,0,1), -90)
result.val().exportStl("MCTS_with_Const.stl")