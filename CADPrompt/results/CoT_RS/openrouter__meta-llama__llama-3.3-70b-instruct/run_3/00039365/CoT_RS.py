from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY").polyline([(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438), (0.6147, 0)]).close().extrude(0.425326)

# Calculate the center of the parallelogram
center_x = (0.6147 + 1.500795 + 0.886095 + 0) / 4
center_y = (0 + 0 + 0.354438 + 0.354438) / 4

# Draw a square inside the parallelogram and extrude it negatively to create a hole
result = result.faces("<Z").workplane().moveTo(center_x - 0.306589 / 2, center_y - 0.25874 / 2).rect(0.306589, 0.25874).cutThruAll()

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")