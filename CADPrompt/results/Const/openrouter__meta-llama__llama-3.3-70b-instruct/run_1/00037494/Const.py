from cadquery import cq

# Step 1: Create a square sketch in the X-Z plane for the outer rectangle
outer_square = cq.Workplane("XZ").rect(0.23077, 0.23077)

# Step 2: Extrude the square sketch along the Y-axis to form the rectangular pipe
outer_extrusion = outer_square.extrude(0.75)

# Step 3: Calculate the dimensions of the inner square by subtracting twice the inside padding from the outer dimensions
inner_width = 0.23077 - 2 * 0.023077
inner_height = 0.23077 - 2 * 0.023077

# Step 4: Create a sketch of the inner square centered at the same point as the outer square
inner_square = cq.Workplane("XZ").rect(inner_width, inner_height)

# Step 5: Extrude the inner square negatively along the Y-axis to create a hole in the rectangular pipe
inner_extrusion = inner_square.extrude(-0.75)

# Combine the outer extrusion and the inner extrusion to create the final rectangular pipe with a hole
result = outer_extrusion.cut(inner_extrusion)

# Export the result as an STL file
result.val().exportStl("Const.stl")