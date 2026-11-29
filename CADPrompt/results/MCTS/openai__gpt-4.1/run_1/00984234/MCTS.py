import cadquery as cq

# Dimensions
main_length = 0.982759
main_width = 0.124138
depth = 0.827586
corner_cut_length = 0.444828
corner_cut_width = main_width
# Positions for corner cuts (relative to lower left corner at (-(main_length/2), -(main_width/2)))

# Start by creating the main rectangle (centered at origin)
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(depth)
)

# Calculate Y position of the bottom face
bottom_y = -main_width / 2
bottom_z = 0  # Extrude goes from z=0 upwards

# Cut bottom left corner
result = (
    result.faces('>Z').workplane(invert=True)
    .transformed(offset=( -main_length/2 + corner_cut_length/2, bottom_y + corner_cut_width/2, 0 ))
    .rect(corner_cut_length, corner_cut_width)
    .cutBlind(-depth)
)

# Cut bottom right corner
result = (
    result.faces('>Z').workplane(invert=True)
    .transformed(offset=( main_length/2 - corner_cut_length/2, bottom_y + corner_cut_width/2, 0 ))
    .rect(corner_cut_length, corner_cut_width)
    .cutBlind(-depth)
)

# Translate to center with respect to width and adjust height by 0.077586 units (Z-up)
# Centering on width is already done by initial sketch, so just translate in Z
result = result.translate((0, 0, 0.077586))

# Export
result.val().exportStl("MCTS.stl")