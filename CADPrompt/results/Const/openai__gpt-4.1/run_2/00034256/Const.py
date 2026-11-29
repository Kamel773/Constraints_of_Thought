import cadquery as cq

# Parameters
base_length = 0.75        # Length of the U-shape (horizontal base)
u_width = 0.3             # Inner width between the U arms
wall_thickness = 0.15     # Thickness of the U arms and base
base_height = 0.15        # Height of the U's base (thickness)
arm_height = 0.45         # Height of the U's arms (vertical part)
closing_extra = 0.45      # Amount by which the closing rectangle is wider than the U's width
closing_rect_width = u_width + closing_extra
closing_rect_length = wall_thickness

# For symmetry, center everything at (0,0)
x0 = -base_length/2
x1 = base_length/2
y0 = -u_width/2
y1 = u_width/2

# STEP 1: Sketch the U-shape profile (base + two vertical arms)
# The U consists of a base rectangle and two vertical arms (left and right)
# Coordinates of the U base
base_rect = cq.Workplane("XY").rect(base_length, wall_thickness).translate((0, y0 + wall_thickness/2, 0))

# Coordinates for left arm
left_arm_x = x0 + wall_thickness/2
left_arm = (
    cq.Workplane("XY")
    .rect(wall_thickness, arm_height)
    .translate((left_arm_x, 0, 0))
    .translate((0, 0, arm_height/2))
)

# Coordinates for right arm
right_arm_x = x1 - wall_thickness/2
right_arm = (
    cq.Workplane("XY")
    .rect(wall_thickness, arm_height)
    .translate((right_arm_x, 0, 0))
    .translate((0, 0, arm_height/2))
)

# STEP 2: Fill the U-shape (the base and the two arms will be fused into one solid later)
# (No extra work; union will be performed after extrusion)

# STEP 3: Add the closing rectangle at the open end of the U
closing_rect_y = 0  # Centered in Y
closing_rect_x = 0  # Centered in X
closing_rect_z = arm_height - (closing_rect_length/2)
closing_rect = (
    cq.Workplane("XY")
    .rect(closing_rect_width, closing_rect_length)
    .translate((closing_rect_x, closing_rect_y, 0))
    .translate((0, 0, closing_rect_z))
)

# STEP 4: Extrude the base of the U-shape to base_height
base_solid = (
    cq.Workplane("XY")
    .rect(base_length, wall_thickness)
    .translate((0, y0 + wall_thickness/2, 0))
    .extrude(base_height)
)

# STEP 5: Extrude vertical arms and closing rectangle to arm_height
# Arms start above the base (at base_height)
left_arm_solid = (
    cq.Workplane("XY")
    .rect(wall_thickness, arm_height)
    .translate((left_arm_x, 0, 0))
    .extrude(arm_height)
    .translate((0, 0, base_height))
)
right_arm_solid = (
    cq.Workplane("XY")
    .rect(wall_thickness, arm_height)
    .translate((right_arm_x, 0, 0))
    .extrude(arm_height)
    .translate((0, 0, base_height))
)
# Closing rectangle sits on top of the arms, at the far end
y_closing = 0  # Centered in Y
z_closing = base_height + arm_height - closing_rect_length/2
closing_rect_solid = (
    cq.Workplane("XY")
    .rect(closing_rect_width, closing_rect_length)
    .translate((0, y_closing, 0))
    .extrude(wall_thickness)
    .translate((0, 0, z_closing))
)

# STEP 6: Union all parts
u_bracket = base_solid.union(left_arm_solid).union(right_arm_solid).union(closing_rect_solid)

# Export the final part
u_bracket.val().exportStl("Const.stl")