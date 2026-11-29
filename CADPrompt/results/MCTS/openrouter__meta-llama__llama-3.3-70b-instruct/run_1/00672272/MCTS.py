from cadquery import cq

# Step 1: Sketch a long rectangle with a length of 0.647727 units and a width of 0.051136 units as the base of the object.
result = cq.Workplane("XY").rect(0.647727, 0.051136)

# Step 2: Extrude the sketched rectangle to a height of 0.025568 units to create the main body of the object.
result = result.extrude(0.025568)

# Step 3: Sketch two small squares, each with a side length of 0.051136 units and 0.040483 units, on the center of the rectangle's shorter edges, symmetrically positioned.
square1 = cq.Workplane("XY").rect(0.040483, 0.051136).extrude(0.008523)
square2 = cq.Workplane("XY").rect(0.040483, 0.051136).extrude(0.008523)

# Step 4: Position the squares symmetrically on the center of the rectangle's shorter edges to complete the object.
result = result.union(square1.translate((0.647727/2 - 0.040483/2, 0, 0.025568 - 0.008523)))
result = result.union(square2.translate((-(0.647727/2 - 0.040483/2), 0, 0.025568 - 0.008523)))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")