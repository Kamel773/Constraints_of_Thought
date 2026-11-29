import cadquery as cq

# Table surface dimensions
surface_length = 1.5
surface_width = 0.32143
surface_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Calculate leg positions (1/3 from ends)
leg_offset_from_end = surface_length / 3  # distance from table end to leg center
left_leg_x = -surface_length / 2 + leg_offset_from_end
right_leg_x = surface_length / 2 - leg_offset_from_end
leg_y = 0  # centered along width

# Create table surface (centered at origin, top at Z = leg_height + surface_height/2)
table_surface = (
    cq.Workplane("XY")
    .box(surface_length, surface_width, surface_height)
    .translate((0, 0, leg_height + surface_height/2))
)

# Create left leg (bottom at Z=0)
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((left_leg_x, leg_y, leg_height/2))
)

# Create right leg (bottom at Z=0)
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((right_leg_x, leg_y, leg_height/2))
)

# Combine all parts
result = table_surface.union(left_leg).union(right_leg)

# Export as STL
result.val().exportStl("CoT.stl")
