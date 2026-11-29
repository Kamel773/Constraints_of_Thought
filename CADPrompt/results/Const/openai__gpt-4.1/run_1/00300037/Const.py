import cadquery as cq

# Parameters
U_length = 0.75
U_width = 0.199115
U_thickness = 0.165929

# U arms thickness (width of arms)
U_arm_width = 0.126106  # Same as square length for natural overlap
# U bottom thickness (space between inner cutout and bottom)
U_bottom_thickness = 0.126106  # Ensure overlap with squares

# Inner cutout dimensions
inner_length = U_length - 2 * U_arm_width
inner_width = U_width - U_bottom_thickness

# Square parameters
square_length = 0.126106
square_width = 0.225664
square_height = U_thickness  # 0.165929

# ----- Step 1 & 2: Draw U shape (extrude first, then cut for solids) -----
# Outer rectangle extruded
outer = cq.Workplane("XY").rect(U_length, U_width).extrude(U_thickness)

# Position of inner rectangle's center for the cut
inner_center_y = -U_width/2 + U_bottom_thickness + (inner_width/2)

# Inner rectangle extruded, then translated
inner = (
    cq.Workplane("XY")
    .rect(inner_length, inner_width)
    .extrude(U_thickness)
    .translate((0, inner_center_y, 0))
)

# U-profile by subtracting inner from outer
profile_U = outer.cut(inner)

# ----- Step 5 & 6: Position and create the left and right squares -----
# Bottom left corner of U: (-U_length/2, -U_width/2)
square_left_x = -U_length/2  # align left edge with U left edge
square_left_y = -U_width/2   # align bottom edge with U bottom edge
# Overlap: Shift square in +x and +y by a small amount (say 30% of square size)
overlap_x = square_length * 0.3
overlap_y = square_width * 0.3
square_left_pos = (square_left_x + overlap_x, square_left_y + overlap_y, 0)

# Bottom right corner of U: (U_length/2, -U_width/2)
square_right_x = U_length/2 - square_length  # align right edge with U right edge
square_right_y = -U_width/2   # align bottom edge with U bottom edge
square_right_pos = (square_right_x - overlap_x, square_right_y + overlap_y, 0)

# Create the squares on the XY plane
square_left = cq.Workplane("XY").rect(square_length, square_width).extrude(square_height).translate(square_left_pos)
square_right = cq.Workplane("XY").rect(square_length, square_width).extrude(square_height).translate(square_right_pos)

# ----- Step 8: Fuse everything -----
final_object = profile_U.union(square_left).union(square_right)

# Export as STL
final_object.val().exportStl("Const.stl")