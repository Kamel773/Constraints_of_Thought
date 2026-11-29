import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Build table top
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(top_thickness)
)

# Calculate offsets to position legs flush with the outer edges
x_offset = (length / 2) - (leg_size / 2)
y_offset = (width / 2) - (leg_size / 2)
z_offset = -leg_height  # Legs start below the tabletop

# Positions for the four legs (relative to table center)
leg_positions = [
    ( x_offset,  y_offset),  # Front right
    (-x_offset,  y_offset),  # Front left
    (-x_offset, -y_offset),  # Back left
    ( x_offset, -y_offset),  # Back right
]

# Add legs at each corner
for x, y in leg_positions:
    result = (
        result
        .faces("-Z")
        .workplane(centerOption="CenterOfMass")
        .transformed(offset=(x, y, 0))
        .rect(leg_size, leg_size)
        .extrude(-leg_height)
    )

# Export as STL
result.val().exportStl("MCTS.stl")