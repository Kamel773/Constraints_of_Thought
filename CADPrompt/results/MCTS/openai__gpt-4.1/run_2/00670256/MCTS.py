import cadquery as cq

# Parameters
total_length = 0.1875  # X
total_width = 0.1875   # Y
extrude_height = 0.75  # Z
padding = 0.014063

# Outer rectangle position (centered at origin)
outer_half_x = total_length / 2
outer_half_y = total_width / 2

# Inner rectangle dimensions
inner_length = total_length - 2 * padding
inner_width = total_width - 2 * padding

# Create the hollow rectangle profile
pipe = (
    cq.Workplane("XY")
    .rect(total_length, total_width)
    .rect(inner_length, inner_width)
    .extrude(extrude_height)
)

# Rotate 90 degrees around x-axis
pipe = pipe.rotate((0, 0, 0), (1, 0, 0), 90)

# Export as STL
pipe.val().exportStl("MCTS.stl")