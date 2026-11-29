from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.47368 units in length and 0.31579 units in width as the base of the block.
result = cq.Workplane("XY").rect(0.47368, 0.31579)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to create the rectangular block.
result = result.extrude(0.75)

# Step 3: Position a cylinder with a diameter of 0.196206 units above the midpoint of the rectangle, such that its top is 0.146132 units below the top surface of the rectangle, and then negatively extrude it through the block to create a circular hole.
result = result.faces("+Z").workplane().center(0.23684, 0.157895).circle(0.098103).extrude(-0.604)

# Step 4: Sketch a thin rectangle with a width of 0.007895 units on the side of the block, aligned with the top of the circular hole and the shorter edge of the rectangle, and then extrude it through the block to create the slit.
result = result.faces("+X").workplane().center(0, 0.157895).rect(0.007895, 0.196132).extrude(-0.47368)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")