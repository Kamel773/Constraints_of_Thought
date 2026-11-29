import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
thickness = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width
leg_height = 0.47129

# Leg positions (1/3 from each end)
leg_offset_from_end = length / 3

# Create tabletop
result = cq.Workplane("XY").box(length, width, thickness)

# Create left leg
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((-(length/2) + leg_offset_from_end, 0, -(thickness/2 + leg_height/2)))
)

# Create right leg
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate(((length/2) - leg_offset_from_end, 0, -(thickness/2 + leg_height/2)))
)

# Combine all parts
assembly = result.union(left_leg).union(right_leg)

# Export to STL
assembly.val().exportStl("ToT.stl")