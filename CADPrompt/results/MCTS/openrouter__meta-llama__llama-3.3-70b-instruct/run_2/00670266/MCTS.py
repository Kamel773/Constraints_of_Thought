from cadquery import cq

# Sketch a rectangle with dimensions 1.08869 units in length and 0.870954 units in width.
result = cq.Workplane("XY").rect(1.08869, 0.870954)

# Extrude the sketched rectangle to a height of 0.108869 units to create the base of the tag.
result = result.extrude(0.108869)

# Apply a fillet of 0.01 units to all edges of the extruded rectangle.
result = result.fillet(0.01)

# Centered just below the top edges, incorporate a small circular cutout with a diameter of 0.195965 units, positioned at an offset of 0.228625 units from the left edge.
result = (result.faces("<Z").workplane().center(0.228625, 0).circle(0.195965/2).cutThruAll())

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")