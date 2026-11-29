import cadquery as cq

# Main workbench top (outer solid)
length = 1.05974
width = 0.362338
depth = width  # 0.362338

workbench = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(depth)
)

# Hollow section (inner cut)
inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632

workbench = (
    workbench
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(inner_length, inner_width)
    .cutBlind(-inner_depth)
)

# Leg dimensions
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

# Leg Y position (centered on width)
leg_y = 0  # Centered

# Leg X positions (left and right)
leg_x_offset = (length / 2) - (leg_length / 2)

# Leg Z position (bottom of the bench)
leg_z = -leg_height

# Left leg
left_leg = (
    cq.Workplane("XY")
    .center(-leg_x_offset, leg_y)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((0, 0, leg_z))
)

# Right leg
right_leg = (
    cq.Workplane("XY")
    .center(leg_x_offset, leg_y)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((0, 0, leg_z))
)

# Combine top and legs
bench_with_legs = workbench.union(left_leg).union(right_leg)

# Rod dimensions
rod_diameter = 0.108522  # slightly less than leg_width
rod_radius = rod_diameter / 2
rod_length = length - leg_length  # distance between the inner faces of the legs

# The position for the rod (just above the bottom of the legs)
rod_z = leg_z + rod_radius + 0.01  # Add small offset above the very bottom

# Rod center X position (centered between legs)
rod_x = 0
# Rod Y position (centered on the width)
rod_y = 0

rod = (
    cq.Workplane("XY")
    .center(rod_x, rod_y)
    .circle(rod_radius)
    .extrude(rod_length)
    .translate((0, 0, rod_z))
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

# Combine all parts
final_bench = bench_with_legs.union(rod)

# Export to STL
final_bench.val().exportStl("ToT.stl")