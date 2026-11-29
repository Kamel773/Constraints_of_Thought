from cadquery import Assembly, Color

# Define the points for the star-shaped sketch
points = [(0, 0.07722659), (1489577, 0.03904715), (7129721, 0.03904715), (1778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-539429, 0.03470857), (-2183747, 0.006074), (-7071871, 0.02429601), (-1865585, 0.036444), (0.0, 0.0772265)]

# Create a polyline from the defined points and close it to form a star shape
polyline = [(point[0], point[1], 0) for point in points]

# Create a CadQuery object
from cadquery import cq
result = cq.Workplane("XY").polyline(polyline).close().extrude(634998086654784)

# Scale the entire star-shaped model by a specified factor
scale_factor = 9.711714302145034
result = result.scale((scale_factor, scale_factor, scale_factor))

# Export the result as an STL file
result.val().exportStl("Const.stl")