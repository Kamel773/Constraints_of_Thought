from cadquery import cq

# Step 1: Create a sketch of a 0.23077 by 0.23077 units square in the X-Z plane.
outer_square = cq.Workplane("XZ").rect(0.23077, 0.23077)

# Step 2: Extrude the square sketch 0.75 units along the Y-axis to form the outer rectangular pipe.
outer_pipe = outer_square.extrude(0.75)

# Step 3: Create a sketch of a 0.18462 by 0.18462 units square in the X-Z plane, centered at the same point as the original square, to define the inner hole of the rectangular pipe.
inner_square = cq.Workplane("XZ").rect(0.18462, 0.18462)

# Step 4: Extrude the smaller square sketch negatively 0.75 units along the Y-axis to create the inner hole of the rectangular pipe.
inner_hole = inner_square.extrude(-0.75)

# Combine the outer pipe and the inner hole to create the rectangular pipe
rectangular_pipe = outer_pipe.cut(inner_hole)

# Save the output as an STL file
rectangular_pipe.val().exportStl("MCTS.stl")