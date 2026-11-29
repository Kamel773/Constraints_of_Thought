from cadquery import cq

# Define the points of the star shape
points = [(0, 0.07722659), (1489577, 0.03904715), (7129721, 0.03904715), (1778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-539429,0.03470857), (-2183747, 0.006074), (-7071871, 0.02429601), (-1865585, 0.036444), (0.0,0.0772265)]

# Create a CadQuery object
obj = cq.Workplane('XY').polyline(points).close()

# Scale the entire model by a factor of 9.711714302145034
obj = obj.scale(9.711714302145034)

# Extrude the star shape by a height of 634998086654784 units
obj = obj.extrude(634998086654784)

# Save the output as an STL file
obj.val().exportStl("CoT.stl")