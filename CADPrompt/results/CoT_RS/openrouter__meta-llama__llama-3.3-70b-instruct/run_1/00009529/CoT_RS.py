
from cadquery import cq

# Create the main rectangle
rect = cq.Workplane('XY').rect(1.5, 0.55102).extrude(0.08347)

# Create the right square
right_square = cq.Workplane('XY').rect(0.438776, 0.438776).extrude(0.280162)

# Create the left square with 75% smaller surface area than the right square
left_square_surface_area = (0.438776 ** 2) * 0.25
left_square_side_length = left_square_surface_area ** 0.5
left_square = cq.Workplane('XY').rect(left_square_side_length, left_square_side_length).extrude(0.127551)

# Combine the shapes
result = rect.union(right_square.translate((0.77562 - 0.438776/2, 0, 0))).union(left_square.translate((-0.77562 + 0.331633/2, 0, 0)))

# Save the output
result.val().exportStl('CoT_RS.stl')
