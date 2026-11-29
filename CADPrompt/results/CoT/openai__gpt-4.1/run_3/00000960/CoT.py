import cadquery as cq

# Parameters for the main rectangle
main_length = 0.75
main_width = 0.75
main_height = 0.00195

# Parameters for the smaller rectangle
small_length = 0.281257
small_width = 0.0625
small_height = main_height  # same height

# Create the main rectangle (box)
main_box = cq.Workplane('XY').box(main_length, main_width, main_height)

# Calculate the position for the smaller rectangle
# Place it so its left edge is flush with the right edge of the main box, and
# its center in Y is halfway up the main rectangle (i.e., at main_width/2)
# The main rectangle is centered at (0,0), so its right edge is at x = +main_length/2
# The smaller rectangle's center along X is at main_length/2 + small_length/2
# Along Y: halfway up, so center at 0 + (main_width/2 - small_width/2)
small_center_x = main_length / 2 + small_length / 2
small_center_y = (main_width / 2) - (small_width / 2)

# Create the smaller rectangle (box) and position it
small_box = (
    cq.Workplane('XY')
    .box(small_length, small_width, small_height)
    .translate((small_center_x, small_center_y, 0))
)

# Combine both solids
result = main_box.union(small_box)

# Export as STL
result.val().exportStl("CoT.stl")