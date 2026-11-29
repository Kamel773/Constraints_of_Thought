import cadquery as cq

# Table dimensions
surface_length = 1.5
surface_width = 0.32143
surface_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Leg positions (1/3 from each end)
leg_offset_from_end = surface_length / 3
leg_y = 0  # centered in y

# Create table surface
surface = (
    cq.Workplane("XY")
    .box(surface_length, surface_width, surface_height)
    .translate((0, 0, leg_height + surface_height / 2))
)

# Create left leg
left_leg_x = -surface_length / 2 + leg_offset_from_end
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((left_leg_x, 0, leg_height / 2))
)

# Create right leg
right_leg_x = surface_length / 2 - leg_offset_from_end
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((right_leg_x, 0, leg_height / 2))
)

# Assemble desk
desk = surface.union(left_leg).union(right_leg)

# Export to STL
# Save as ToT.stl
# (Commented out so code can be safely previewed)
desk.val().exportStl("ToT.stl")