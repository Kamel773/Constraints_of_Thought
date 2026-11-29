import cadquery as cq

# Table surface dimensions
surface_length = 1.5
surface_width = 0.32143
surface_height = 0.064286

# Table leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Table top position (origin at center of table surface, z=0 at bottom of surface)
surface = cq.Workplane("XY").box(surface_length, surface_width, surface_height)

# Calculate leg positions: each leg is 1/3 of the length from each end
leg_offset_x = (surface_length / 2) - (surface_length / 3)
leg_z = -(surface_height / 2) - (leg_height / 2)  # Below the tabletop

# Left leg
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((-leg_offset_x, 0, leg_z))
)

# Right leg
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((leg_offset_x, 0, leg_z))
)

# Combine all parts
result = surface.union(left_leg).union(right_leg)

# Export as STL
result.val().exportStl("CoT_RS.stl")