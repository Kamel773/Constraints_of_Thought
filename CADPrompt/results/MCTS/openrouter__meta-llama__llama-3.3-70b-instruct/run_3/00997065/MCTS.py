from cadquery import cq

# Create a new CadQuery script
result = cq.Workplane("XY").rect(1.1056, 1.22951)

# Extrude the sketch to a depth of 1.0 units
result = result.extrude(1.0)

# Fillet the edges of the square
result = result.faces("<Z").fillet(0.1)

# Add two small rectangles to the left and right edges of the square
result = result.faces("<Z").rect(1.76342, 0.368852).extrude(0.737704)

# Extrude the completed sketch to a depth of 0.122951 units
result = result.faces("<Z").rect(1.1056, 1.22951).extrude(0.122951)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")