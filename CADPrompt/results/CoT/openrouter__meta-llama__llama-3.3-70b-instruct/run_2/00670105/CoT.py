from cadquery import cq

# Create a new CadQuery assembly is not needed in this case

# Define the points for the pentagonal shape
points = [(0, 0), (0.477273, 0), (0.477273 + 0.204545 / 2, 0.2727275), (0.477273 / 2, 0.2727275), (0, 0.2727275)]

# Create a polygon from the points
pentagon = cq.Workplane("XY").polyline(points).close()

# Extrude the pentagonal shape to create a prism
prism = pentagon.extrude(0.75)

# Save the prism to an STL file
result = prism.val().exportStl("CoT.stl")