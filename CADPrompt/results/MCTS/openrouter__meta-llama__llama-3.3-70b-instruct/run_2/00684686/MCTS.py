from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.231564 units in length and 0.028954 units in width to serve as the base of the rectangular plate.
result = cq.Workplane("XY").rect(0.231564, 0.028954)

# Step 2: Extrude the sketched rectangle to a height of 0.926255 units to form the rectangular plate.
result = result.extrude(0.926255)

# Step 3: Sketch a smaller rectangle inside the original rectangle with dimensions 0.12897 units in length and 0.0072375 units in width, positioned at the bottom of the original object with a small space of 0.005463 units between the bottom of the new rectangle and the bottom of the original rectangle.
hole = cq.Workplane("XY").rect(0.12897, 0.0072375).extrude(-0.479215)

# Position the hole at the bottom of the original object
hole = hole.translate((0, 0, 0.005463))

# Cut the hole from the original object
result = result.cut(hole)

# Adjust the position of the entire part by translating it by (-0.050509, -0.014477, 0.286873) units to achieve the desired placement.
result = result.translate((-0.050509, -0.014477, 0.286873))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")