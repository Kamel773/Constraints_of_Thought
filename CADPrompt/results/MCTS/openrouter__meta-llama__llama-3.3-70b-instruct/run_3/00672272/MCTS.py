from cadquery import cq

# Step 1: Sketch a long rectangle with a length of 0.647727 units and a width of 0.051136 units as the base of the object.
result = cq.Workplane("XY").rect(0.647727, 0.051136)

# Step 2: Extrude the long rectangle to a height of 0.025568 units to create the main body of the object.
result = result.extrude(0.025568)

# Step 3: Sketch two small squares, each with a side length of 0.051136 units and 0.040483 units, on the center of the rectangle's shorter edges, to serve as the bases for the symmetric protrusions.
small_square = cq.Workplane("XY").rect(0.040483, 0.051136)

# Step 4: Extrude the small squares to a height of 0.008523 units to create the symmetric protrusions on the object.
small_square = small_square.extrude(0.008523)

# Position the small squares symmetrically on the center of the rectangle's shorter edges
result = result.union(small_square.translate((0.647727/2 - 0.040483/2, 0, 0.025568)))
result = result.union(small_square.translate((-(0.647727/2 - 0.040483/2), 0, 0.025568)))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")