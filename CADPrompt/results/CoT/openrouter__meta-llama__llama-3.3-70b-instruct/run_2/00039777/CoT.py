from cadquery import cq

# Define the vertices of the pentagon-like shape
verts = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (15676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]

# Create a polygon from the vertices
pentagon = cq.Workplane('XY').polyline(verts).close()

# Extrude the polygon to the specified height
extruded_pentagon = pentagon.extrude(0.103604)

# Translate and rotate the extruded pentagon for proper orientation
result = extruded_pentagon.translate((0,0, 0)).rotate((0, 0, 0), (1, 0, 0), 0)

# Save the result as an STL file
result.val().exportStl('CoT.stl')