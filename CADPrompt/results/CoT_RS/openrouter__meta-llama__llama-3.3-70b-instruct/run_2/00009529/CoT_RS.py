from cadquery import cq

# Create the main rectangle
rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)

# Create the square on the right
square_right = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162)

# Create the square on the left with 75% smaller surface area than the square on the right
# Since area is proportional to the square of the side length, we need to reduce the side length by a factor of sqrt(0.25) = 0.5 to achieve75% reduction in area
square_left = cq.Workplane("XY").rect(0.438776 *0.5, 0.438776* 0.5).extrude(0.280162 / 2)

# Update the dimensions of the squares based on the problem description
square_right = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162)
square_left = cq.Workplane("XY").rect(0.331633, 0.331633).extrude(0.127551)

# Position the squares on the left and right sides of the rectangle
assembly = rect.union(square_right.translate((0.75 - 0.438776/2, 0, 0))).union(square_left.translate((-0.75 + 0.331633/2, 0, 0)))

# Save the output as an STL file
assembly.val().exportStl("CoT_RS.stl")