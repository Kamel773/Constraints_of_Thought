from cadquery import cq

# Create a sketch of a rectangle with a length of 0.875 units and a width of 0.15 units.
result = cq.Workplane("XY").rect(0.875, 0.15)

# Select the corners to fillet
result = result.edges("<-X and <-Y").fillet(0.25)
result = result.edges(">X and <-Y").fillet(0.25)

# Extrude the sketch with rounded corners to a height of 1.5 units to form the main body of the object.
result = result.extrude(1.5)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners.
result = result.faces("+Z").workplane().center(0.425, 0).circle(0.15).cutThruAll().center(0.425, -0.15 + 0.639071).circle(0.15).cutThruAll()

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")