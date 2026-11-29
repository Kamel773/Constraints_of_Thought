import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used but informative
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Define pentagon vertices (Y is vertical)
# 1. Top vertex
v_top = (0, top_height)
# 2. Middle left vertex
v_mid_left = (-mid_length/2 + mid_shift, 0)
# 3. Bottom left vertex
v_bot_left = (-bottom_length/2 + bottom_shift, -bottom_height)
# 4. Bottom right vertex
v_bot_right = (bottom_length/2 + bottom_shift, -bottom_height)
# 5. Middle right vertex
v_mid_right = (mid_length/2 + mid_shift, 0)

# Arrange points in order (counter-clockwise or clockwise)
pts = [v_top, v_mid_left, v_bot_left, v_bot_right, v_mid_right]

# Build the pentagonal prism
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_length)
)

# Export as STL
result.val().exportStl("CoT.stl")