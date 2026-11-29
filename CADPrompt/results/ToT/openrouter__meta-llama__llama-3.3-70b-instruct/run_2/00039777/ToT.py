from cadquery import cq

cq = cq
# Define the points of the pentagon-like shape
points = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]

# Create a polygon from the points
pentagon = cq.Workplane("XY").polyline(points).close()

# Extrude the polygon to the specified height
result = pentagon.extrude(0.103604)

# Translate and rotate the object for proper orientation
final_result = result.translate((0, 0, 0)).rotate((0, 0, 0), (1, 0, 0), 0)

# Export the result as an STL file
final_result.val().exportStl("ToT.stl")