from cadquery import Assembly, Plane, Sketch, Workplane

# Step 1: Sketch a rectangle with a length of 1.5 units, a width of 0.017559 units, and a height of 0.546823 units.
rect = Workplane().rect(1.5, 0.017559).extrude(0.546823)

# Step 2 & 3: Cut out three circular holes from the rectangle, each with a diameter of 0.301003 units, positioned symmetrically near the top left corner and aligned along the rectangle's length.
hole_diameter = 0.301003
hole_spacing = hole_diameter + 0.050167
hole1_center = (0.446488, 0.050167, 0)
hole2_center = (hole1_center[0] + hole_spacing, hole1_center[1], 0)
hole3_center = (hole2_center[0] + hole_spacing, hole1_center[1], 0)
holes = [
    Workplane().circle(hole_diameter / 2).translate(hole1_center[0], hole1_center[1]).extrude(-0.546823),
    Workplane().circle(hole_diameter / 2).translate(hole2_center[0], hole2_center[1]).extrude(-0.546823),
    Workplane().circle(hole_diameter / 2).translate(hole3_center[0], hole3_center[1]).extrude(-0.546823)
]
result = rect.cut(holes[0]).cut(holes[1]).cut(holes[2])

# Step 4: Rotate the final part 180 degrees around the Z-axis for the correct orientation.
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")