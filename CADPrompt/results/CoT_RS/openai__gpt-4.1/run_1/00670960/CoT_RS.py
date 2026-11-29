import cadquery as cq
import math

# Plate dimensions
rect_length = 0.75         # along X
rect_width = 0.605769      # along Y
thickness = 0.018035

# Trapezium dimensions
base_length = 0.375        # along X (on short edge of rectangle)
side_length = 0.028846     # angular sides
base_angle_deg = 45
base_angle_rad = math.radians(base_angle_deg)

# Calculate trapezium top_length using law of cosines (isosceles)
top_length = base_length - 2 * side_length * math.cos(base_angle_rad)

# Calculate vertical height of the trapezium
trapezium_height = side_length * math.sin(base_angle_rad)

# Calculate offset for trapezium center (slightly right of center)
offset_x = 0.04  # positive means to the right (tweakable)

# Rectangle center at (0,0)
# Shorter edge is along Y, so attach trapezium to top edge (Y = rect_width/2)
rect_center_x = 0
rect_center_y = 0
attach_y = rect_width / 2

# Trapezium base (bottom) is at Y = rect_width/2, center shifted right by offset_x
trap_base_y = attach_y
trap_base_left_x  = offset_x - base_length/2
trap_base_right_x = offset_x + base_length/2

# Trapezium top (top) is at Y = attach_y + trapezium_height
trap_top_y = attach_y + trapezium_height
trap_top_left_x  = offset_x - top_length/2
trap_top_right_x = offset_x + top_length/2

# Begin CadQuery operations
result = (
    cq.Workplane("XY")
    # Draw rectangle plate
    .rect(rect_length, rect_width).extrude(thickness)
    # Now add the trapezium as a thin feature
    .faces("<Z").workplane()
    .polyline([
        (trap_base_left_x, trap_base_y),
        (trap_base_right_x, trap_base_y),
        (trap_top_right_x, trap_top_y),
        (trap_top_left_x, trap_top_y),
        (trap_base_left_x, trap_base_y)  # close
    ])
    .close()
    .extrude(thickness)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
