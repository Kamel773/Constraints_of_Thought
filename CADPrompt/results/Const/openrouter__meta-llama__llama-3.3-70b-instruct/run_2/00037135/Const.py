from cadquery import cq

# Define the points for the polyline resembling the letter 'h'
points = [(-0.05430806, 0.05735744), (-0.05430806, -0.05851911), (-0.04704762, -0.05851911), (-0.0383351, -0.00217813), (0.00232334, -0.00217813), (0.0116167, -0.06200412), (0.01742505, -0.06200412), (0.01452087, 0.01030982), (-0.02875133, 0.01030982), (-0.0450147, 0.05735744), (-0.05430806, 0.05735744)]

# Create a polyline using the defined points
polyline = cq.Workplane().polyline(points)

# Close the polyline to form a loop
loop = polyline.close()

# Extrude the loop along the Z-axis by 0.1016 meters
extrusion = loop.extrude(0.1016)

# Scale the entire object by a factor of 7.38186180173805
scaled_object = extrusion.val().scale(7.38186180173805)

# Rotate the object by -90 degrees around the X-axis
rotated_x = scaled_object.rotate(cq.Vector(1, 0, 0), -90)

# Rotate the object by -90 degrees around the Z-axis
final_object = rotated_x.rotate(cq.Vector(0, 0, 1), -90)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")