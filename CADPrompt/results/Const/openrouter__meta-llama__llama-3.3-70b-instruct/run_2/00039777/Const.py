from cadquery import cq

# Define the vertices of the pentagon-like shape
point1 = (0, 0)
point2 = (0.725228, 0)
point3 = (0.932436, 0.725228/4 + 0.0155)
point4 = (1.05676, 0.725228/2)
point5 = (0.932436, 0.725228 - (0.725228/4 + 0.0155))
point6 = (0.725228, 0.725228)
point7 = (0, 0.725228)

# Create a polygon from the defined vertices
polygon = [point1, point2, point3, point4, point5, point6, point7]

# Break down the top two edges into two edges at an obtuse angle
top_edge1 = [(0.725228/2, 0), point3]
top_edge2 = [point2, (0.725228/2, 0)]
top_edge3 = [(0.725228/2, 0.725228), point5]
top_edge4 = [point6, (0.725228/2, 0.725228)]

# Create a new polygon with the broken down edges
new_polygon = [point1, (0.725228/2, 0), point3, point4, point5, (0.725228/2, 0.725228), point7]

# Extrude the new polygon to the specified height
height = 0.103604
result = cq.Workplane('XY').polyline(new_polygon).close().extrude(height)

# Save the result to an STL file
result.val().exportStl("Const.stl")