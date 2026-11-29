from cadquery import cq

# Define the points of the 5-sided star shape in a 2D space
point1 = (0, 0.07722659)
point2 = (0.01489577, 0.03904715)
point3 = (0.07129721, 0.03904715)
point4 = (0.01778815, 0.01070181)
point5 = (0.05105054, -0.0378901)
point6 = (0, -0.0083879)
point7 = (-0.0539429, -0.03470857)
point8 = (-0.02183747, 0.006074)
point9 = (-0.07071871, 0.02429601)
point10 = (-0.01865585, 0.036444)
point11 = (0.0, 0.0772265)

# Create a polyline from the defined points to form the star shape and close it
polyline = [cq.Vector(*point1), cq.Vector(*point2), cq.Vector(*point3), cq.Vector(*point4), cq.Vector(*point5), cq.Vector(*point6), cq.Vector(*point7), cq.Vector(*point8), cq.Vector(*point9), cq.Vector(*point10), cq.Vector(*point11)]

# Create a CadQuery object
result = cq.Workplane('XY').polyline(polyline).close().extrude(0.0634998086654784)

# Scale the result
scaled_result = result.scale((9.711714302145034, 9.711714302145034, 9.711714302145034))

# Export the result as an STL file
scaled_result.val().exportStl("Const.stl")