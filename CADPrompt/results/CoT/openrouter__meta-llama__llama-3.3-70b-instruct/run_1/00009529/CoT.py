from cadquery import cq

# Create the main rectangle
rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)

# Create the square on the right
square_right = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162)

# Create the square on the left with 75% smaller surface area than the square on the right
# The surface area of a square is side^2, so we need to find the side length of the smaller square
# Let's denote the side length of the larger square as 'a' and the side length of the smaller square as 'b'
# We know that b^2 = 0.25 * a^2, because the surface area of the smaller square is 75% smaller
# So, b = sqrt(0.25 * a^2) = 0.5 * a
# Given a = 0.438776, we can calculate b
side_length_left = 0.5 * 0.438776
square_left = cq.Workplane("XY").rect(side_length_left, side_length_left).extrude(0.127551)

# Position the squares on the left and right sides of the rectangle
assembly = rect.union(square_right.translate((0.5 * (1.5 - 0.438776), 0, 0.08347)))
assembly = assembly.union(square_left.translate((-0.5 * (1.5 - side_length_left), 0, 0.08347)))

# Save the output
result = assembly.val().exportStl("CoT.stl")