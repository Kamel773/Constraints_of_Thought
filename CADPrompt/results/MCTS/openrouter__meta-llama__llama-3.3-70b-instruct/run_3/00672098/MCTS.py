from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.337772 units in length, 0.75 units in width
base_rect = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Step 1 (continued): Sketch a smaller rectangle inside it to form the U shape, leaving a margin of 0.01816 units on the sides and top
smaller_rect = cq.Workplane("XY").rect(0.337772 - 2 * 0.01816, 0.75 - 2 * 0.01816).translate((0.01816, 0.01816)).extrude(0.021792)

# Step 2: Cut out the smaller rectangle from the center of the base rectangle to form the U-shaped sketch
u_shape = base_rect.cut(smaller_rect)

# Save the output as an STL file
u_shape.val().exportStl("MCTS.stl")