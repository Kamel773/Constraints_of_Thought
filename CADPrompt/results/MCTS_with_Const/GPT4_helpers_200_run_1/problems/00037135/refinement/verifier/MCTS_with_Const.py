import cadquery as cq
import math
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]
scale_factor = 7.38186180173805
scaled_points = [(x * scale_factor, y * scale_factor) for (x, y) in points]
bench = cq.Workplane("XY").polyline(scaled_points).close().extrude(0.1016 * scale_factor)
bench_rot = bench.rotate((0,0,0), (1,0,0), -90)
bench_rot = bench_rot.rotate((0,0,0), (0,0,1), -90)
result = bench_rot
result.val().exportStl("MCTS_with_Const.stl")