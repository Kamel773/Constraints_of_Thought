from cadquery import Assembly, Plane, Workplane

# Define the points for the polyline
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]

# Create a new workplane
wp = Workplane('XY')

# Sketch the polyline
polyline = wp.polyline(points)

# Close the polyline to form a loop
loop = polyline.close()

# Extrude the sketch along the Z-axis
bench = loop.extrude(0.1016)

# Scale the entire object
scaled_bench = bench.scale(7.38186180173805)

# Rotate the object first by -90 degrees around the X-axis, and then by -90 degrees around the Z-axis
rotated_bench = scaled_bench.rotate(Workplane('XY'), -90).rotate(Workplane('XZ'), -90)

# Export the result as an STL file
rotated_bench.val().exportStl('ToT.stl')