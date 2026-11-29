import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
first_hole_offset_x = 0.446488
hole_offset_y_from_top = 0.050167
hole_spacing = hole_diameter + 0.050167
num_holes = 3

# The plate is on XY with Z as thickness
plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate Y position for holes (0,0) is center; y positive upward, x rightward
# Plate center to top edge is width/2, so the Y coordinate of the hole center is:
hole_center_y = (width / 2) - hole_offset_y_from_top
# The X coordinate of the first hole is:
hole_center_x0 = (-length / 2) + first_hole_offset_x

# Prepare a list of hole X positions
hole_centers_x = [hole_center_x0 + i * hole_spacing for i in range(num_holes)]

# Add the holes
result = plate.faces(">Z").workplane().pushPoints([(x, hole_center_y) for x in hole_centers_x]).hole(hole_diameter)

# Rotate 180 degrees around Z axis
final_part = result.rotate((0, 0, 0), (0, 0, 1), 180)

final_part.val().exportStl("MCTS_with_CoT.stl")