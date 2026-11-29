from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.47368 units in length and 0.31579 units in width on the X-Y plane as the base of the block.
result = cq.Workplane("XY").rect(0.47368, 0.31579)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to create the rectangular block.
result = result.extrude(0.75)

# Step 3: Create a cylinder with a diameter of 0.196206 units and position it above the midpoint of the rectangle, with its top 0.146132 units below the top surface of the block, to prepare for cutting the circular hole.
cylinder = cq.Workplane("XY").circle(0.098103).extrude(0.75 + 0.146132)
result = result.cut(cylinder.translate((0.47368/2, 0.31579/2, 0.75 - 0.146132)))

# Step 4: Sketch a thin rectangle with a width of 0.007895 units on the side of the block where the slit should be, aligned with the top of the circular hole and the shorter edge of the rectangle, and extrude it through the block to a depth of 0.196132 units to create the slit.
slit = cq.Workplane("XY").rect(0.007895, 0.31579).extrude(-0.196132)
result = result.cut(slit.translate((0.47368/2, 0, 0.75 - 0.146132 - 0.196132)))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")