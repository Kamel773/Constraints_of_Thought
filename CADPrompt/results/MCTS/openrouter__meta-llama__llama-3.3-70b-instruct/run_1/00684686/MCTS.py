from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.231564 units in length and 0.028954 units in width to serve as the base of the rectangular plate.
rect = cq.Workplane("XY").rect(0.231564, 0.028954)

# Step 2: Extrude the sketched rectangle to a height of 0.926255 units to create the rectangular plate.
plate = rect.extrude(0.926255)

# Step 3: Sketch a smaller rectangle inside the original rectangle with dimensions 0.12897 units in length and 0.007977 units in width, positioned at the bottom of the original object with a small space of 0.005463 units between the bottom of the new rectangle and the bottom of the original rectangle.
small_rect = cq.Workplane("XY").rect(0.12897, 0.007977).translate((0, 0, 0.005463))

# Step 4: Negatively extrude the smaller rectangle to create a rectangular hole in the original object and then translate the entire part by (-0.050509, -0.014477, 0.286873) units to achieve the desired placement.
result = plate.cut(small_rect.extrude(-0.926255)).translate((-0.050509, -0.014477, 0.286873))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")