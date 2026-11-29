import cadquery as cq

# Base rectangle dimensions
length = 0.647727
width = 0.051136
height = 0.025568

# Small square protrusion dimensions
sq_length = length / 16  # 0.0404829375
sq_width = width        # 0.051136
sq_height = height / 3  # 0.008522666666666667

# Create base rectangular prism
result = cq.Workplane('XY').box(length, width, height)

# Positions for square protrusions (centered on short edges)
y_center = 0  # centered in Y
offset_x = (length / 2) - (sq_length / 2)
z_top = height / 2

# Add protrusions to both ends
for x_sign in [-1, 1]:
    x_pos = x_sign * offset_x
    result = result.workplane(offset=z_top)
    result = result.center(x_pos, y_center)
    result = result.rect(sq_length, sq_width).extrude(sq_height)

result.val().exportStl("MCTS_with_Const.stl")