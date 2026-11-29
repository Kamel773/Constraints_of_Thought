from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.5 units, a width of 0.017559 units, and a height of 0.546823 units as the base plate.
result = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)

# Step 2 & 3: Cut out three circular holes from the rectangle, each with a diameter of 0.301003 units, positioned symmetrically near the top left corner and aligned along the rectangle's length.
hole_diameter = 0.301003
hole_spacing = hole_diameter + 0.050167
hole1_x = 0.446488
hole1_y = 0.050167
result = (
    result
    .faces("+Z").workplane().center(hole1_x, hole1_y).hole(hole_diameter)
    .faces("+Z").workplane().center(hole1_x + hole_spacing, hole1_y).hole(hole_diameter)
    .faces("+Z").workplane().center(hole1_x + 2 * hole_spacing, hole1_y).hole(hole_diameter)
)

# Step 4: Rotate the final part 180 degrees around the Z-axis for the correct orientation.
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")