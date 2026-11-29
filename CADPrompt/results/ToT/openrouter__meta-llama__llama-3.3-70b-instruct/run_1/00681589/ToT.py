from cadquery import cq

# Define the points of the star shape
points = [(0, 0.07722659), (0.01489577, 0.03904715), (0.07129721, 0.03904715), (0.01778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-0.0539429, -0.03470857), (-0.02183747, 0.006074), (-0.07071871, 0.02429601), (-0.01865585, 0.036444), (0.0, 0.0772265)]

# Create a new CadQuery assembly
assembly = cq.Assembly()

# Create a new CadQuery workplane
workplane = cq.Workplane('XY').moveTo(points[0][0], points[0][1])

# Draw the star shape
for point in points[1:]:
    workplane = workplane.lineTo(point[0], point[1])

# Close the polyline to complete the star shape
workplane = workplane.close()

# Extrude the star shape by a height of 0.0634998086654784 units
result = workplane.extrude(0.0634998086654784)

# Scale the entire model by a factor of 9.711714302145034
result = result.scale(9.711714302145034)

# Export the result as an STL file
result.val().exportStl("ToT.stl")