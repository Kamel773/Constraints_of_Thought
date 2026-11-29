# Import the CadQuery library
from cadquery import cq

# Define the points for the star shape
points = [(0, 0.07722659), (01489577, 0.03904715), (07129721, 0.03904715), (01778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-0539429,0.03470857), (-02183747, 0.006074), (-07071871, 0.02429601), (-01865585, 0.036444), (0.0,0.0772265)]

# Create a new CadQuery object
result = (cq.Workplane("XY").polyline(points).close().extrude(0634998086654784))

# Scale the entire model by a factor of 9.711714302145034
result = result.scale((9.711714302145034, 9.711714302145034, 9.711714302145034))

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")