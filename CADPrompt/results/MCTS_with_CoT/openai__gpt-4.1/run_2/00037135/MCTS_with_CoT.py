import cadquery as cq
import math
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]
wp = cq.Workplane("XY")
sketch = wp.polyline(points).close()
solid = sketch.extrude(0.1016)
scale_factor = 7.38186180173805
scaled_solid = solid.val().scale((scale_factor, scale_factor, scale_factor))
final_solid = cq.Workplane("XY").newObject([scaled_solid])
final_solid = final_solid.rotate((0, 0, 0), (1, 0, 0), -90)
final_solid = final_solid.rotate((0, 0, 0), (0, 0, 1), -90)
final_solid.val().exportStl("MCTS_with_CoT.stl")