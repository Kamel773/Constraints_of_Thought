from cadquery import cq

# Define the points for the polyline
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]

# Create a new CadQuery object
bench = cq.Workplane('XY').polyline(points).close()

# Scale the entire object by a factor of 7.38186180173805 before extrusion
bench = bench.scale((7.38186180173805, 7.38186180173805, 1))

# Extrude the sketch along the Z-axis by 0.1016 meters
bench = bench.extrude(0.1016)

# Rotate the object first by -90 degrees around the X-axis, and then by -90 degrees around the Z-axis
bench = bench.rotate((1, 0, 0), -90).rotate((0, 0, 1), -90)

# Export the object as an STL file
bench.val().exportStl("MCTS.stl")