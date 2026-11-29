import cadquery as cq

# Tabletop dimensions
TABLETOP_LENGTH = 1.5
TABLETOP_WIDTH = 0.32143
TABLETOP_HEIGHT = 0.064286

# Leg dimensions
LEG_LENGTH = 0.064286
LEG_WIDTH = 0.32143
LEG_HEIGHT = 0.47129

# Calculate leg X positions (inset by 1/3 of tabletop length from each end)
INSET = TABLETOP_LENGTH / 3
LEFT_LEG_XMIN = INSET
RIGHT_LEG_XMIN = TABLETOP_LENGTH - INSET - LEG_LENGTH

# All components are placed with their minimum Z at 0

# Tabletop: positioned so bottom touches Z=0
# We'll build everything in the same coordinate system (origin at (0,0,0))
tabletop = (
    cq.Workplane("XY")
    .box(TABLETOP_LENGTH, TABLETOP_WIDTH, TABLETOP_HEIGHT, centered=(False, False, False))
)

# Left leg: positioned under the tabletop, inset from left edge
left_leg = (
    cq.Workplane("XY")
    .transformed(offset=(LEFT_LEG_XMIN, 0, 0))
    .box(LEG_LENGTH, LEG_WIDTH, LEG_HEIGHT, centered=(False, False, False))
)

# Right leg: positioned under the tabletop, inset from right edge
right_leg = (
    cq.Workplane("XY")
    .transformed(offset=(RIGHT_LEG_XMIN, 0, 0))
    .box(LEG_LENGTH, LEG_WIDTH, LEG_HEIGHT, centered=(False, False, False))
)

# Combine all parts
desk = tabletop.union(left_leg).union(right_leg)

# Export as STL
desk.val().exportStl("Const.stl")