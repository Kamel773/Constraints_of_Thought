from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to create the base of the main cylinder.
main_cylinder = cq.Workplane('XY').circle(0.75).extrude(0.1)

# Step 2: Extrude the sketched circle to a height of 0.1 units to form the main cylinder.
# This step is already included in the previous step.

# Step 3: Sketch four circles, each with a diameter of 0.1124 units, positioned symmetrically around the center of the main cylinder in a square layout,
# taking into account the calculated offset and padding.
offset = 0.75 / 2 - 0.0562 - 0.041187
holes = (
    cq.Workplane('XY').circle(0.0562).extrude(-0.1)  # Create a hole
    .translate((offset, offset, 0))  # Move to the first position
    + cq.Workplane('XY').circle(0.0562).extrude(-0.1)  # Create another hole
    .translate((-offset, offset, 0))  # Move to the second position
    + cq.Workplane('XY').circle(0.0562).extrude(-0.1)  # Create another hole
    .translate((-offset, -offset, 0))  # Move to the third position
    + cq.Workplane('XY').circle(0.0562).extrude(-0.1)  # Create the last hole
    .translate((offset, -offset, 0))  # Move to the fourth position
)

# Combine the main cylinder and the holes, then rotate the entire configuration by 45 degrees to align the square of holes diagonally relative to the main cylinder's axis.
result = main_cylinder.cut(holes).rotate((0, 0, 1), (0, 0, 0), 45)

# Rotate the part 90 degrees around the Y-axis and adjust its position to center it properly in the 3D space.
result = result.rotate((0, 1, 0), (0, 0, 0), 90).translate((0, 0, -0.05))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")