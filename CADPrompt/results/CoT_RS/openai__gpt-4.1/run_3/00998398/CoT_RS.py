import cadquery as cq

# Parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used for vertices, only for reference
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Define pentagon vertices (in XY plane)
# 1. Top vertex
v_top = (0, top_height)
# 2. Middle left
v_mid_left = (-mid_length/2 + mid_shift, 0)
# 3. Bottom left
v_bot_left = (-bottom_length/2 + bottom_shift, -bottom_height)
# 4. Bottom right
v_bot_right = (bottom_length/2 + bottom_shift, -bottom_height)
# 5. Middle right
v_mid_right = (mid_length/2 + mid_shift, 0)

# List of vertices in order (counter-clockwise or as described)
pentagon_pts = [
    v_top,
    v_mid_left,
    v_bot_left,
    v_bot_right,
    v_mid_right
]

# Create the prism
result = (
    cq.Workplane("XY")
      .polyline(pentagon_pts)
      .close()
      .extrude(extrude_length)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")