from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.16102 units in length and 0.0729 units in width as the base shape for the plate.
rect = cq.Workplane("XY").rect(1.16102, 0.0729)

# Step 2: Extrude the sketched rectangle to a height of 1.5 units to form the rectangular plate.
plate = rect.extrude(1.5)

# Step 3 & 4: Cut out two small symmetric holes with a diameter of 0.072899 units from the extruded rectangle
hole1 = cq.Workplane("XY").circle(0.072899 / 2).extrude(1.5)
hole2 = hole1.translate((1.16102 - 0.252909 - 0.127776, 0, 0))
holes = hole1.union(hole2).translate((0, -0.0729 / 2 + 0.072899 / 2, 1.5 - 0.595655))
result = plate.cut(holes)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")