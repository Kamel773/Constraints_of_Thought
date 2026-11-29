import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
thickness = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width
leg_height = 0.47129

# Calculate leg positions (centered along width, offset 1/3 from ends)
leg_offset_from_end = length / 3

# Tabletop: create at Z = 0
result = cq.Workplane("XY").box(length, width, thickness, centered=(True, True, False))

# Left leg position (X)
left_leg_x = -length/2 + leg_offset_from_end
# Right leg position (X)
right_leg_x = length/2 - leg_offset_from_end

# Both legs: bottoms flush with tabletop bottom (Z=0)
leg_z = 0  # bottom at Z=0, top at Z=leg_height

# Add left leg
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(left_leg_x, 0, thickness))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)

# Add right leg
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(right_leg_x, 0, thickness))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)

# Export as STL
result.val().exportStl("MCTS.stl")