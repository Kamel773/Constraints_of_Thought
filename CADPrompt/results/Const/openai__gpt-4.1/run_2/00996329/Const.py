import cadquery as cq

# Dimensions
width = 0.333333      # Thickness of the bracket (extrusion depth)
height = 0.083333     # Height of the vertical leg
length = 0.666667     # Length of the horizontal leg (0.75 - height)
leg_width = 0.083333  # Width of the horizontal leg

# Step 1: Sketch the vertical leg rectangle (standing at the origin)
# We'll use the XY plane and start the vertical leg at (0, 0)
vertical_leg = cq.Workplane('XY').rect(width, height)

# Step 2: Sketch the horizontal leg rectangle attached at the bottom right of the vertical leg
# The bottom right corner of the vertical leg is at (width/2, -height/2)
# The horizontal leg should start with its left edge aligned to the right edge of the vertical leg
# and its bottom edge aligned with the bottom of the vertical leg.
horiz_leg_corner_x = width / 2 + leg_width / 2  # Center of horizontal leg along x
horiz_leg_corner_y = -height / 2 + length / 2  # Center of horizontal leg along y

horizontal_leg = (
    cq.Workplane('XY')
      .moveTo(horiz_leg_corner_x, horiz_leg_corner_y)
      .rect(leg_width, length)
)

# Step 3: Union the two rectangles to form the L-profile
# Both vertical_leg and horizontal_leg are just wires (2D), so union will not work.
# Instead, we should create both rectangles on the same workplane before extrusion, or combine them as wires, then extrude.
# Here is the corrected approach:

profile = (
    cq.Workplane('XY')
      .rect(width, height)  # vertical leg
      .moveTo(horiz_leg_corner_x, horiz_leg_corner_y)
      .rect(leg_width, length)  # horizontal leg
)

# Step 4: Extrude the L-profile to 3D (depth = width)
result = profile.extrude(width)

# Export to STL
result.val().exportStl("Const.stl")