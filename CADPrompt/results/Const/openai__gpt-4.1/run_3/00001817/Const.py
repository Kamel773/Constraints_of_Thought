import cadquery as cq

# Table top dimensions
TABLE_TOP_LENGTH = 1.20302
TABLE_TOP_WIDTH = 0.55872
TABLE_TOP_HEIGHT = 0.020134

# Leg dimensions
LEG_LENGTH = 0.060403
LEG_WIDTH = 0.060403
LEG_HEIGHT = 0.75

# Compute the Z position for the bottom of the tabletop (assume tabletop at Z=0 at bottom)
TABLE_TOP_Z = LEG_HEIGHT  # Table top sits on top of legs

# Create the tabletop
# By convention, build from (0,0,0) and then move if necessary

table_top = (
    cq.Workplane("XY")
    .box(TABLE_TOP_LENGTH, TABLE_TOP_WIDTH, TABLE_TOP_HEIGHT)
    .translate((0, 0, TABLE_TOP_Z + TABLE_TOP_HEIGHT/2))
)

# Calculate leg positions
x_offset = (TABLE_TOP_LENGTH / 2) - (LEG_LENGTH / 2)
y_offset = (TABLE_TOP_WIDTH / 2) - (LEG_WIDTH / 2)
leg_z = LEG_HEIGHT / 2  # Center of leg at half its height

# Corner positions
leg_positions = [
    ( x_offset,  y_offset),  # Front right
    (-x_offset,  y_offset),  # Front left
    (-x_offset, -y_offset),  # Back left
    ( x_offset, -y_offset),  # Back right
]

# Create all four legs
legs = []
for x, y in leg_positions:
    leg = (
        cq.Workplane("XY")
        .box(LEG_LENGTH, LEG_WIDTH, LEG_HEIGHT)
        .translate((x, y, leg_z))
    )
    legs.append(leg)

# Combine tabletop and legs
result = table_top
for leg in legs:
    result = result.union(leg)

# Export as STL
result.val().exportStl("Const.stl")