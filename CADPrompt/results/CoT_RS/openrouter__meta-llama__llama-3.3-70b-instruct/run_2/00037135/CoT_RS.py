from cadquery import Assembly, cq

cq = cq

# Define the points for the polyline
points = [(-05430806, 0.05735744), (-0.05430806,0.05851911), (-0.04704762,0.05851911), (-0383351, -0.00217813), (0.00232334, -0.00217813), (0116167, -0.06200412), (0.01742505, -0.06200412), (01452087, 0.01030982), (-02875133, 0.01030982), (-0.0450147, 0.05735744), (-05430806, 0.05735744)]

# Create a new CadQuery object
bench = cq.Workplane('XY').polyline(points).close().extrude(0.1016)

# Scale, rotate and export the object
result = (bench
           .scale([7.38186180173805, 7.38186180173805, 7.38186180173805])
           .rotate((90, 0, 0))  # rotate by 90 degrees around the X-axis
           .rotate((0, 0, 90)))  # rotate by 90 degrees around the Z-axis

result.val().exportStl("CoT_RS.stl")