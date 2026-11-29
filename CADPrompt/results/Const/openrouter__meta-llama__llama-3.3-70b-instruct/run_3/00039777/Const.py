from cadquery import cq

# Define the vertices of the pentagon-like shape.
vertex1 = (0, 0)
vertex2 = (0.725228, 0)
vertex3 = (0.932436, 0.725228/4 + 0.0155)
vertex4 = (1.05676, 0.725228/2)
vertex5 = (0.932436, 0.725228 - (0.725228/4 + 0.0155))
vertex6 = (0.725228, 0.725228)
vertex7 = (0, 0.725228)

# Create a polygon from the defined vertices.
polygon = [vertex1, vertex2, (0.725228, 0.725228/4 + 0.0155), vertex3, vertex4, vertex5, (0.725228, 0.725228 - (0.725228/4 + 0.0155)), vertex6, vertex7, vertex1]

# Extrude the modified polygon to the specified height.
result = cq.Workplane('XY').polyline(polygon).close().extrude(0.103604)

# Translate the extruded object for proper orientation.
result = result.translate((0, 0, 0))

# Rotate the translated object for proper orientation.
result = result.rotate((0, 0, 0), (0, 0, 1), 0)

# Save the result as an STL file.
result.val().exportStl("Const.stl")