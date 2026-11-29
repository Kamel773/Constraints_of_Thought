from cadquery import cq

# Create the main rectangle
rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)

# Create the square on the right
square_right = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.255102)

# Create the square on the left with 75% smaller surface area than the right square
surface_area_right = 0.438776 * 0.438776
surface_area_left = surface_area_right * 0.25
side_length_left = surface_area_left ** 0.5
square_left = cq.Workplane("XY").rect(side_length_left, side_length_left).extrude(0.127551)

# Calculate the surface area of the squares
surface_area_right = 0.438776 * 0.438776
surface_area_left = side_length_left * side_length_left

# Check if the surface area of the square on the left is 75% smaller than the square on the right
assert round(surface_area_left, 6) == round(surface_area_right * 0.25, 6), "Surface area of the left square is not 75% smaller than the right square"

# Check if the larger square on the right is extruded by twice the amount of the smaller square on the left
assert round(0.255102, 6) == round(0.127551 * 2, 6), "Extrusion height of the right square is not twice the extrusion height of the left square"

# Assemble the model by placing the squares on the left and right edges of the rectangle
assembly = rect.union(square_right.translate((0.5 * (1.5 - 0.438776), 0, 0))).union(square_left.translate((-0.5 * (1.5 - side_length_left), 0, 0)))

# Save the model to an STL file
assembly.val().exportStl("CoT.stl")