from cadquery import cq

# Step 1: Create a regular hexagon with a specified side length
hexagon_side_length = 1.50001
hexagon = cq.Workplane('XY').polygon(6, hexagon_side_length)

# Step 2: Extrude the hexagon to a specified height
hexagon_height = 0.409382
hexagon_extrusion = hexagon.extrude(hexagon_height)

# Step 3: Draw a smaller square with specified side lengths centered at the same point as the hexagon
square_side_length = 0.867904
square = cq.Workplane('XY').rect(square_side_length, square_side_length).rotateAboutCenter((0, 0, 1), 45)

# Step 4: Extrude the square upwards to create a tiered effect
square_height = 0.272921
square_extrusion = square.extrude(square_height)

# Combine the hexagon and square extrusions
result = hexagon_extrusion.union(square_extrusion)

# Export the result as an STL file
result.val().exportStl("Const.stl")