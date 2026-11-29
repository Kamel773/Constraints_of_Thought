from cadquery import cq

# Step 1: Sketch a short, wide cylinder with a width of 0.325804 units and a diameter of 0.651607 units.
result = cq.Workplane("XY").circle(0.651607 / 2).extrude(0.325804)

# Step 2: Extrude a rectangular block from the top, center of one sector of the cylinder's curved surface,
# with dimensions 0.201998 units in width, 0.065161 units in height, and 0.839006 units in length,
# and adjust its positioning to be centered and slightly raised relative to the top surface of the cylinder.
result = result.faces("<Z").workplane().center(0, 0).rect(0.201998, 0.839006).extrude(0.065161)

# Step 3: Position the rectangular block at the precise location on the cylinder by applying the necessary translation and rotation operations
# to achieve the desired centered and slightly raised placement.
result = result.translate((0, 0, 0.325804 - 0.065161 / 2))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")