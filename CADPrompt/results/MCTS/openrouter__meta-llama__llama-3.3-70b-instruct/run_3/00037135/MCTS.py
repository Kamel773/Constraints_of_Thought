from cadquery import cq

# Define the points for the polyline
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]

# Create a new CadQuery object
bench = cq.Workplane('XY').polyline(points).close().extrude(0.1016)

# Scale and rotate the object
bench = bench.translate((0, 0, 0)).rotate(90, (0, 0, 0)).rotate(90, (0, 0, 1))

# Export the object as an STL file
bench.val().exportStl("MCTS.stl")