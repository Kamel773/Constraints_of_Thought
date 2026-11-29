import cadquery as cq

# Parameters
total_width = 0.75
total_height = 0.5
depth = 0.25
cutout_size = 0.25

# Calculate cutout position
# The cutout is centered horizontally on the top edge
cutout_center_x = 0  # Centered horizontally
# Its top edge is aligned with the rectangle's top edge (y = +0.25), and it extends downward
rect_top_y = total_height / 2
cutout_top_y = rect_top_y
cutout_bottom_y = cutout_top_y - cutout_size
# The vertical center of the cutout:
cutout_center_y = (cutout_top_y + cutout_bottom_y) / 2

# Base rectangle (centered at origin)
result = (
    cq.Workplane("XY")
    .rect(total_width, total_height)
    .extrude(depth)
)

# Make the cutout shape on a workplane at z=0
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .extrude(depth)
)

# Subtract the cutout
final = result.cut(cutout)

# Export to STL
final.val().exportStl("ToT.stl")