from cadquery import cq

# Define the points for the polyline
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]

# Create a polyline using the defined points
polyline = [cq.Vector(*point) for point in points]

# Close the polyline to form a loop
loop = polyline + [polyline[0]]

# Create a CadQuery object
bench = cq.Workplane("XY").polyline(loop).close().extrude(0.1016)

# Scale the entire object by a factor of 7.38186180173805
scaled_bench = bench.scale(7.38186180173805)

# Rotate the scaled object by -90 degrees around the X-axis
rotated_bench_x = scaled_bench.rotate((1, 0, 0), -90)

# Rotate the object by -90 degrees around the Z-axis
final_bench = rotated_bench_x.rotate((0, 0, 1), -90)

# Export the final object as an STL file
final_bench.val().exportStl("Const.stl")