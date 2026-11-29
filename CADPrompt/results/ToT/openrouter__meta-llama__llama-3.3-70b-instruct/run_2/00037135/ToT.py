from cadquery import cq

# Define the points for the polyline
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]

# Create a new CADQuery workplane
workplane = cq.Workplane('XY')

# Create a polyline from the points
polyline = workplane.polyline(points)

# Close the polyline to form a loop
loop = polyline.close()

# Extrude the loop along the Z-axis
bench = loop.extrude(0.1016)

# Scale the bench
bench = bench.val().scale((7.38186180173805, 7.38186180173805, 7.38186180173805))

# Rotate the bench around the X-axis
bench = bench.rotate((1, 0, 0), -90)

# Rotate the bench around the Z-axis
bench = bench.rotate((0, 0, 1), -90)

# Export the bench as an STL file
bench.val().exportStl("ToT.stl")