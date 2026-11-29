from cadquery import cq

# Create the main rectangle
rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)

# Create the square on the right
square_right = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162)

# Create the square on the left with 75% smaller surface area and half the extrusion height
square_left = cq.Workplane("XY").rect(0.331633, 0.331633).extrude(0.127551)

# Position the squares on the left and right sides of the rectangle
assembly = (rect
            .union(square_right.translate((0.75 - 0.438776/2, -0.27551, 0)))
            .union(square_left.translate((-0.75 + 0.331633/2, -0.27551, 0)))
           )

# Save the assembly to an STL file
assembly.val().exportStl("CoT_RS.stl")