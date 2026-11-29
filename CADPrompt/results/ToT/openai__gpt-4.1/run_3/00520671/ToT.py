import cadquery as cq

# Parameters
outer_dia = 1.5
outer_height = 0.06
inner_dia = 0.75
inner_height = 0.375
rect_len = 0.21
rect_wid = 0.45
padding = 0.12

# Base cylinder
result = cq.Workplane("XY").circle(outer_dia/2).extrude(outer_height)

# Inner cylinder
result = result.union(
    cq.Workplane("XY").circle(inner_dia/2).extrude(inner_height)
)

# Calculate rectangle position (on right side of inner cylinder, padding from edge of outer)
# Rectangle center X: outer_radius - padding - (rect_len/2)
rect_center_x = (outer_dia/2) - padding - (rect_len/2)
rect_center_y = 0
rect_lower_z = 0  # Start at base

# Cut rectangle from base cylinder
result = result.cut(
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_len, rect_wid)
    .extrude(outer_height + 0.01)  # Slightly higher to ensure clean cut
)

# Export
result.val().exportStl("ToT.stl")