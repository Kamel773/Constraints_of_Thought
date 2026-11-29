import cadquery as cq

# Dimensions
rect_width = 0.75
rect_height = 0.664347
trapezoid_base1 = 0.280836  # short base
trapezoid_base2 = 0.562673  # long base
trapezoid_height = 0.374227
extrude_depth = rect_height

# 1. Create base rectangle at origin
result = cq.Workplane("XY")

# 2. Rectangle points (centered at (0, 0))
rect_p1 = (-rect_width/2, -rect_height/2)
rect_p2 = (rect_width/2, -rect_height/2)
rect_p3 = (rect_width/2, rect_height/2)
rect_p4 = (-rect_width/2, rect_height/2)

# 3. Trapezoid points
# Attach the longer base (base2) to the top short edge of the rectangle
# Rectangle top edge: from rect_p3 to rect_p4
# We'll align trapezoid's base2 to this edge, centered
trapezoid_center_x = 0  # Centered with the rectangle
trapezoid_base2_y = rect_height/2  # y-coordinate of rectangle's top edge
trapezoid_base2_x1 = trapezoid_center_x - trapezoid_base2/2
trapezoid_base2_x2 = trapezoid_center_x + trapezoid_base2/2

trapezoid_base1_y = trapezoid_base2_y + trapezoid_height  # move up by height
# For a right trapezoid, the right angle is at the right end of base2 (as viewed from above)
# So, left side is slanted
trapezoid_base1_x1 = trapezoid_base2_x1  # left end stays aligned vertically
trapezoid_base1_x2 = trapezoid_base1_x1 + trapezoid_base1  # right end is base1 units to the right

# Build the combined profile (rectangle + trapezoid)
sketch = (
    cq.Workplane("XY")
    .moveTo(*rect_p1)
    .lineTo(*rect_p2)
    .lineTo(*rect_p3)
    .lineTo(trapezoid_base2_x2, trapezoid_base2_y)  # move along rectangle top edge to right
    .lineTo(trapezoid_base1_x2, trapezoid_base1_y)  # right, up
    .lineTo(trapezoid_base1_x1, trapezoid_base1_y)  # left along short base
    .lineTo(trapezoid_base2_x1, trapezoid_base2_y)  # down to left corner of long base
    .lineTo(*rect_p4)
    .close()
)

solid = sketch.extrude(extrude_depth)

# Export as STL
solid.val().exportStl("Const.stl")