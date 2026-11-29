from cadquery import cq

# Define the points for the polyline
points = [(-05430806, 0.05735744), (-0.05430806,0.05851911), (-0.04704762,0.05851911), (-0383351, -0.00217813), (0.00232334, -0.00217813), (0116167, -0.06200412), (0.01742505, -0.06200412), (01452087, 0.01030982), (-02875133, 0.01030982), (-0.0450147, 0.05735744), (-05430806, 0.05735744)]

# Create a new CadQuery object
bench = cq.Workplane('XY').polyline(points).close()

# Extrude the sketch along the Z-axis
bench = bench.extrude(0.1016)

# Scale the entire object
bench = bench.translate((0,0, 0))
bench = bench.scale((7.38186180173805, 7.38186180173805, 7.38186180173805))

# Rotate the object around the X-axis and Z-axis
bench = bench.rotate((1, 0, 0), -90).rotate((0,0, 1), -90)

# Export the object as an STL file
bench.val().exportStl("CoT.stl")