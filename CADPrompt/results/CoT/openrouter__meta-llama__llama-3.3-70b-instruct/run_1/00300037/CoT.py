from cadquery import cq

# Create a new CadQuery assembly
# The error occurs because cadquery.cq does not have an Assembly attribute.
# Instead, we can directly create and manipulate objects.

# Draw a U-shaped sketch on the X-Y plane
U_shape = (cq.Workplane("XY").rect(0.75, 0.199115).extrude(0.165929)
            .faces("<Z").fillet(0.01))

# Create two square sketches at the bottom left and bottom right corners
square_left = (cq.Workplane("XY").rect(0.126106, 0.225664).extrude(0.165929)
               .translate((0, -0.199115/2 + 0.225664/2, 0)))

square_right = (cq.Workplane("XY").rect(0.126106, 0.225664).extrude(0.165929)
                .translate((0.75 - 0.126106, -0.199115/2 + 0.225664/2, 0)))

# Combine the U-shaped object and the two squares
result = U_shape.union(square_left).union(square_right)

# Save the result as an STL file
result.val().exportStl("CoT.stl")