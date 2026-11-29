from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.5 units, a width of 0.017559 units, and a height of 0.546823 units as the base plate.
result = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)

# Step 2: Cut out three circular holes from the rectangle, each with a diameter of 0.301003 units.
hole_diameter = 0.301003
hole1 = result.faces("+Z").workplane().center(0.446488, 0.050167).hole(hole_diameter)
hole2 = hole1.faces("+Z").workplane().center(0.446488 + hole_diameter + 0.050167, 0.050167).hole(hole_diameter)
hole3 = hole2.faces("+Z").workplane().center(0.446488 + 2 * (hole_diameter + 0.050167), 0.050167).hole(hole_diameter)

# Step 3: Position the circular holes at the specified distances from the edges of the rectangle and space them apart along the length of the rectangle as described, then rotate the resulting part 180 degrees around the Z-axis.
result = hole3.rotate((0,0,0), (0, 0, 1), 180)

# Step 4: Finalize the rectangular plate by ensuring all dimensions and hole positions are accurately implemented and the part is oriented correctly after rotation.
result = result.val()
result.exportStl("MCTS.stl")