import cadquery as cq

# Table surface dimensions
surface_length = 1.5
surface_width = 0.32143
surface_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = surface_width
leg_height = 0.47129

# Table top origin is at (0,0,0), let's place table surface centered at Z=surface_height/2
# The bottom of the table surface is at Z=0

desk = cq.Workplane('XY').box(surface_length, surface_width, surface_height)

# Calculate leg positions (1/3 from each end)
leg_offset_from_edge = surface_length / 3

# X positions for legs (relative to table center)
x_leg_left = -surface_length/2 + leg_offset_from_edge + leg_length/2
x_leg_right = surface_length/2 - leg_offset_from_edge - leg_length/2

# Legs start at the bottom of the table surface, so Z is -(surface_height/2) - (leg_height/2)
z_leg = -surface_height/2 - leg_height/2

# Left leg
leg_left = (
    cq.Workplane('XY')
    .box(leg_length, leg_width, leg_height)
    .translate((x_leg_left, 0, z_leg))
)

# Right leg
leg_right = (
    cq.Workplane('XY')
    .box(leg_length, leg_width, leg_height)
    .translate((x_leg_right, 0, z_leg))
)

# Combine desk surface and legs
result = desk.union(leg_left).union(leg_right)

# Export as STL
result.val().exportStl("CoT.stl")
