import cadquery as cq

# Dimensions
horizontal_length = 0.024896
vertical_total_length = 0.752339
extrude_depth = 0.018672
thickness = 0.018 # Chosen for a visible solid
curve_offset = 0.034 # Curve displacement (controls curvature)
curve_length = 0.15 # Spline segment length along y

# Start sketch
wp = cq.Workplane('XY')

# Define 2D profile points
# Start at (0, 0)
p0 = (0, 0)
# Horizontal segment
p1 = (horizontal_length, 0)
# Spline curve up and left: control point for curvature
p2 = (horizontal_length - curve_offset, curve_length / 2)
# Spline end point
p3 = (horizontal_length - curve_offset, curve_length)
# Straight vertical segment up to full length
p4 = (horizontal_length - curve_offset, vertical_total_length)
# Close the profile with thickness
p5 = (horizontal_length - curve_offset + thickness, vertical_total_length)
p6 = (horizontal_length + thickness, curve_length)
p7 = (horizontal_length + thickness, 0)

# Build the wire
profile = (
    wp.moveTo(*p0)
    .lineTo(*p1)
    .spline([p2, p3])
    .lineTo(*p4)
    .lineTo(*p5)
    .lineTo(*p6)
    .lineTo(*p7)
    .close()
)

# Extrude to make 3D solid
result = profile.extrude(extrude_depth)

# Export
result.val().exportStl("MCTS_with_CoT.stl")