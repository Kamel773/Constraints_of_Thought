import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width
leg_height = 0.47129

# Leg positions (centered along width, 1/3 from each end along length)
leg1_x = -length/2 + length/3
leg2_x = length/2 - length/3
leg_y = 0  # center on width

# Start with the tabletop
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Add left leg
result = (
    result.union(
        cq.Workplane("XY")
        .workplane(offset=-leg_height)
        .center(leg1_x, leg_y)
        .rect(leg_length, leg_width)
        .extrude(leg_height)
    )
)

# Add right leg
result = (
    result.union(
        cq.Workplane("XY")
        .workplane(offset=-leg_height)
        .center(leg2_x, leg_y)
        .rect(leg_length, leg_width)
        .extrude(leg_height)
    )
)

# Export as STL
result.val().exportStl("MCTS.stl")