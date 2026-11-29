from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.231564 units in length and 0.028954 units in width as the base of the plate.
result = cq.Workplane("XY").rect(0.231564, 0.028954)

# Step 2: Extrude the sketched rectangle to a height of 0.926255 units to form the main body of the plate.
result = result.extrude(0.926255)

# Step 3: Sketch a smaller rectangle inside the original rectangle with dimensions 0.12897 units in length and 0.0072375 units in width, positioned at the bottom of the original object with a small space of 0.005463 units between the bottom of the new rectangle and the bottom of the original rectangle.
hole = cq.Workplane("XY").rect(0.12897, 0.0072375).translate((0.050509 + 0.101782, -0.014477 - 0.014477, 0.926255 - 0.005463 - 0.0072375))

# Step 4: Negatively extrude the smaller rectangle to create a rectangular hole in the original object and then translate the entire part by (-0.050509, -0.014477, 0.286873) units to achieve the desired placement.
result = result.cut(hole.extrude(-0.926255, combine=True))
result = result.translate((-0.050509, -0.014477, 0.286873))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")