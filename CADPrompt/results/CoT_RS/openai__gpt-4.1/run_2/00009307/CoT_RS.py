
import cadquery as cq

# Table surface dimensions
surface_length = 1.5
surface_width = 0.32143
surface_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Calculate leg offsets (1/3 from each end)
leg_offset_from_end = surface_length / 3

# Create table surface
surface = (
    cq.Workplane("XY")
    .box(surface_length, surface_width, surface_height)
)

# Z position for legs (they start below the table surface)
leg_z = - (leg_height / 2 + surface_height / 2)

# Left leg center X position
left_leg_x = -surface_length / 2 + leg_offset_from_end
# Right leg center X position
right_leg_x = surface_length / 2 - leg_offset_from_end

# Legs are flush with the table width; y=0
leg1 = (
    cq.Workplane("XY")
    .transformed(offset=(left_leg_x, 0, leg_z))
    .box(leg_length, leg_width, leg_height)
)

leg2 = (
    cq.Workplane("XY")
    .transformed(offset=(right_leg_x, 0, leg_z))
    .box(leg_length, leg_width, leg_height)
)

# Combine all parts
result = surface.union(leg1).union(leg2)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
