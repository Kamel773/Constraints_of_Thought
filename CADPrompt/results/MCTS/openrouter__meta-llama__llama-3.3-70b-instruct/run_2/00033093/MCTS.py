from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.16102 units in length and 0.0729 units in width as the base shape for the plate.
result = cq.Workplane("XY").rect(1.16102, 0.0729)

# Step 2: Extrude the sketched rectangle to a height of 1.5 units to create the rectangular plate.
result = result.extrude(1.5)

# Step 3: Cut out two small symmetric holes with a diameter of 0.072899 units from the extruded rectangle, positioned 0.252909 units from the left edge and 0.127776 units from the right edge, and 0.595655 units from the top of the rectangle.
result = (result
     .faces("+Z").workplane().center((0.252909 - 1.16102/2), 0).hole(0.072899/2)
     .faces("+Z").workplane().center((0.127776 - 0.0729/2 + 1.16102/2), 0).hole(0.072899/2)
)

# Step 4: Position the holes symmetrically and parallel to each other, ensuring the left hole is 0.252909 units from the left edge and the right hole is 0.127776 units from the right edge of the rectangle, and then confirm the plate is complete with the specified dimensions and cutouts.
result = result.val().exportStl("MCTS.stl")