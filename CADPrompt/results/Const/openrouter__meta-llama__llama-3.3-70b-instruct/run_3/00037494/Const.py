from cadquery import cq

# Step 1: Create a sketch of a square with dimensions 0.23077 by 0.23077 units in the X-Z plane
outer_square = cq.Workplane("XZ").rect(0.23077, 0.23077)

# Step 2: Extrude the square 0.75 units along the Y-axis to create the outer pipe
outer_pipe = outer_square.extrude(0.75)

# Step 3: Calculate the dimensions of the inner square by subtracting twice the inside padding from the original square dimensions
inner_width = 0.23077 - 2 * 0.023077
inner_height = 0.23077 - 2 * 0.023077

# Step 4: Create a sketch of the inner square with dimensions 0.18462 by 0.18462 units, centered at the same point as the original square
inner_square = cq.Workplane("XZ").rect(inner_width, inner_height)

# Step 5: Extrude the inner square negatively along the Y-axis by 0.75 units to create a hole in the original extrusion
inner_pipe = inner_square.extrude(-0.75)

# Create the final solid by subtracting the inner pipe from the outer pipe
final_solid = outer_pipe.cut(inner_pipe)

# Export the final solid as an STL file
final_solid.val().exportStl("Const.stl")