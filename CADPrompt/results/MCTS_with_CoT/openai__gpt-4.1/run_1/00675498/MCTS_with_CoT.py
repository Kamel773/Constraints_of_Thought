import cadquery as cq
# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347
# Trapezoid dimensions
trap_height = 0.374227
trap_base_small = 0.280836
trap_base_large = 0.562673
# Start the 2D sketch
wp = cq.Workplane("XY")
# Draw the rectangle first, center at origin
rect = wp.rect(rect_length, rect_width)
# The rectangle's short side is along Y (rect_width)
# Attach the trapezoid to the positive Y side of the rectangle
# Calculate the Y coordinate of the rectangle's top edge
rect_top_y = rect_width / 2
# Position the trapezoid so its longer base aligns with the rectangle's top edge
# Trapezoid points:
# Start at (-(trap_base_large/2), rect_top_y)
# Go to (trap_base_large/2, rect_top_y)
# Go to (trap_base_small/2, rect_top_y + trap_height)
# Go to (-(trap_base_small/2), rect_top_y + trap_height)
# Close
trap_points = [
    (-(trap_base_large/2), rect_top_y),
    (trap_base_large/2, rect_top_y),
    (trap_base_small/2, rect_top_y + trap_height),
    (-(trap_base_small/2), rect_top_y + trap_height)
]
profile = rect.polyline(trap_points).close()
# Extrude the combined profile
result = profile.extrude(rect_width)
result.val().exportStl("MCTS_with_CoT.stl")