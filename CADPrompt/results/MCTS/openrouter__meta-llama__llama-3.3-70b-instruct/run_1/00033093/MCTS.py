from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.16102 units in length and 0.0729 units in width as the base shape for the plate.
result = cq.Workplane("XY").rect(1.16102, 0.0729)

# Step 2: Extrude the sketched rectangle to a height of 1.5 units to create the rectangular plate.
result = result.extrude(1.5)

# Step 3 & 4: Cut out two small symmetric holes with a diameter of 0.072899 units from the extruded rectangle,
# positioned such that the left hole is 0.252909 units from the left edge and the right hole is 0.127776 units from the right edge,
# and both are 0.595655 units from the top of the rectangle.
result = (result
    .faces("+Z").workplane(-0.595655).hole(0.072899 / 2)
    .faces("+Z").workplane(-0.595655).hole(0.072899 / 2))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")