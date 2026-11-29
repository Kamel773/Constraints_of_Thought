from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.00875 units, a width of 0.74801 units, and a height of 0.03125 units to form the base object.
result = cq.Workplane("XY").rect(0.74801, 0.00875).extrude(0.03125)

# Step 2: Extrude the sketched rectangle to a height of 0.03125 units to form the base object.
# This step is already included in Step 1.

# Step 3: Create a small rectangular cutout with a width of 0.1625 units and a height of 0.0125 units, positioned 0.01875 units from the left edge and approximately 1/4th the length of the original shape from the bottom edge, and cut it out from the base object.
# Calculate the position of the cutout from the bottom edge.
cutout_length_from_bottom = 0.00875 / 4
result = result.faces("+Z").fillet(0.001)
# Create the cutout.
cutout = (cq.Workplane("XY")
             .rect(0.1625, 0.0125)
             .extrude(-0.03125, combine=False))
# Position the cutout at the correct location.
cutout = cutout.translate((0.01875, 0.00875 - cutout_length_from_bottom, 0))
# Cut out the cutout from the base object.
result = result.cut(cutout)

# Step 4: Position the cutout at the correct distance from the bottom edge of the base object, which is approximately 0.0021875 units from the bottom, to finalize the rectangular object with the specified cutout.
# This step is already included in Step 3.

# Save the result to an STL file.
result.val().exportStl("MCTS.stl")