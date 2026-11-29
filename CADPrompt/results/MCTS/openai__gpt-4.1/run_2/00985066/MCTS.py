import cadquery as cq

# Dimensions (in meters)
leg_length = 0.05      # length (thickness) of leg
leg_width = 0.35       # width of leg (front to back)
top_length = 1.175     # length of tabletop (side to side)
top_width = 0.35       # width of tabletop (front to back)
leg_height = 0.725     # height of legs
tabletop_thickness = 0.025  # thickness of tabletop

# The legs are at the ends of the tabletop
# Let's build one leg, the other leg, and the tabletop, then union all

# Compute X positions
half_top_length = top_length / 2
half_leg_length = leg_length / 2

# Left leg center X
left_leg_x = -half_top_length + half_leg_length
# Right leg center X
right_leg_x = half_top_length - half_leg_length
# Y center (all centered)
leg_y = 0

# Z positions:
# Legs start at Z=0, go up to leg_height.
# Tabletop sits on top of legs: tabletop bottom at leg_height, top at leg_height + tabletop_thickness

table = (
    # Left leg
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
    .translate((left_leg_x, leg_y, 0))
    # Right leg
    .union(
        cq.Workplane("XY")
        .box(leg_length, leg_width, leg_height, centered=(True, True, False))
        .translate((right_leg_x, leg_y, 0))
    )
    # Tabletop (horizontal section)
    .union(
        cq.Workplane("XY")
        .box(top_length, top_width, tabletop_thickness, centered=(True, True, False))
        .translate((0, 0, leg_height))
    )
)

# Export to STL

# Save as 'MCTS.stl' in current directory
table.val().exportStl("MCTS.stl")