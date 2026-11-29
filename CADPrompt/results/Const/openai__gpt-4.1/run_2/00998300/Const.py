import cadquery as cq

# Units are in meters
# Parameters
VERTICAL_LENGTH = 0.036    # X (thickness/depth)
VERTICAL_WIDTH = 0.0135    # Y (width)
VERTICAL_HEIGHT = 0.9      # Z (height)

HORIZ_LENGTH = 0.24        # X (horizontal arm length)
HORIZ_WIDTH = VERTICAL_WIDTH
HORIZ_EXTRUDE = VERTICAL_LENGTH

# 1. Create main vertical rectangle (T stem)
vertical_body = (
    cq.Workplane('XY')
    .rect(VERTICAL_LENGTH, VERTICAL_WIDTH, centered=True)
    .extrude(VERTICAL_HEIGHT)
)

# 2. The vertical_body is now a solid. Its center is at (0,0,VERTICAL_HEIGHT/2)

# 3. Create the horizontal rectangle (T arm) sketch
# Position: Its center should be at Z = VERTICAL_HEIGHT - 0.15 - (HORIZ_WIDTH/2)
# But since we want the horizontal rectangle center to be 0.15m below the top face,
# and its own thickness is HORIZ_WIDTH, we need to place it so its center is at:
# z_arm_center = VERTICAL_HEIGHT - 0.15 - (HORIZ_WIDTH/2)
# But since the rectangle is extruded along X, not Z, we need to extrude along X, so place on YZ plane.

# The extrusion will be along X, so we'll create on 'YZ' plane
z_arm_center = VERTICAL_HEIGHT - 0.15 - (HORIZ_WIDTH/2)

horizontal_arm = (
    cq.Workplane('YZ')
    .workplane(offset=z_arm_center)
    .rect(HORIZ_LENGTH, HORIZ_WIDTH, centered=True)
    .extrude(HORIZ_EXTRUDE, both=True)  # Both sides to center arm on YZ
)

# 4. Align the horizontal arm to the vertical body's width axis (Y axis)
# Since both are centered at Y=0, no translation needed on Y
# On X, the stem is centered at X=0, and the arm is extruded along X and centered, so they intersect at center
# No additional translation needed

# 5. Fuse the arm and the vertical body
result = vertical_body.union(horizontal_arm)

# 6. Export
result.val().exportStl("Const.stl")