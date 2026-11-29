import cadquery as cq

# Given parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used for vertices
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Calculate pentagon vertex coordinates
# Top vertex
v_top = (0, top_height)
# Middle left
v_mid_left = (-mid_length/2 + mid_shift, 0)
# Bottom left
v_bot_left = (-bottom_length/2 + bottom_shift, -bottom_height)
# Bottom right
v_bot_right = (bottom_length/2 + bottom_shift, -bottom_height)
# Middle right
v_mid_right = (mid_length/2 + mid_shift, 0)

pentagon_pts = [
    v_top,
    v_mid_left,
    v_bot_left,
    v_bot_right,
    v_mid_right
]

# 1. Sketch the irregular pentagon on the XY plane
pentagon_wire = (
    cq.Workplane('XY')
    .polyline(pentagon_pts)
    .close()
)

# 2. Extrude the pentagon sketch vertically by extrude_length
prism = pentagon_wire.extrude(extrude_length)

# 3. Align the prism so its base lies flat on the XY plane (already the case)
# (No further transformation needed as extrusion is upwards from XY plane)

# Export to STL
prism.val().exportStl("MCTS.stl")