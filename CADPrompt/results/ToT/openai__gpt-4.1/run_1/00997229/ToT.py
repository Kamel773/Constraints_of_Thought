import cadquery as cq

# Parameters
total_length = 0.848067
handle_width = 0.197368
small_end_diam = 0.157782
large_end_diam = 0.196626
hole_diam = 0.094737
thickness = 0.04  # Reasonable thickness for the wrench

# Calculate positions for the centers of the circles
half_length = total_length / 2
half_handle = handle_width / 2

# The circle centers are offset to ensure the handle is tangent to the circles
# The offset from the center is (total_length/2 - circle_radius)
small_radius = small_end_diam / 2
large_radius = large_end_diam / 2

# Calculate the offset along the X axis (handle length) from the origin
small_end_x = - (half_length - small_radius)
large_end_x = (half_length - large_radius)

# Start a sketch for the profile
result = (
    cq.Workplane("XY")
    # Draw left (small) circle
    .moveTo(small_end_x, 0)
    .circle(small_radius)
    # Draw right (large) circle
    .moveTo(large_end_x, 0)
    .circle(large_radius)
    # Draw the handle rectangle connecting the two circles
    .moveTo(small_end_x, -half_handle)
    .lineTo(large_end_x, -half_handle)
    .lineTo(large_end_x, half_handle)
    .lineTo(small_end_x, half_handle)
    .close()
    .extrude(thickness)
)

# Cut hole in small circle end
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .moveTo(small_end_x, 0)
    .hole(hole_diam, depth=thickness)
)
# Cut hole in large circle end
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .moveTo(large_end_x, 0)
    .hole(hole_diam, depth=thickness)
)

# Export as STL
result.val().exportStl("ToT.stl")