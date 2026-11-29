from cadquery import cq

# Define the points of the star shape
points = [(0, 0.07722659), (0.01489577, 0.03904715), (0.07129721, 0.03904715), (0.01778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-0.0539429, -0.03470857), (-0.02183747, 0.006074), (-0.07071871, 0.02429601), (-0.01865585, 0.036444), (0.0, 0.0772265)]

# Create a CadQuery assembly
assem = cq.Assembly()

# Create a CadQuery workplane
wp = cq.Workplane('XY')

# Draw the star shape using the points
star = wp.polyline(points).close().extrude(0.0634998086654784)

# Scale the star shape
scaled_star = star.scale(9.711714302145034, 9.711714302145034, 9.711714302145034)

# Add the scaled star shape to the assembly
assem.add(scaled_star)

# Save the model to an STL file
assem.val().exportStl('CoT.stl')