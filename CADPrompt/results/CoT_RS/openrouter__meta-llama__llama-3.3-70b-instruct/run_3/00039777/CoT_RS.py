from cadquery import cq

# Define the points for the pentagon-like shape
points = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (15676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]

# Create a polygon from the points
pentagon = cq.Workplane('XY').polyline(points).close()

# Extrude the polygon to the specified height
pentagon_extruded = pentagon.extrude(0.103604)

# Translate and rotate the object for proper orientation
result = pentagon_extruded.translate((0,0, 0)).rotate((0, 0, 0), (0, 0, 1), 0)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")