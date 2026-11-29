import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Rectangle base, extruded
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Y coordinate for all holes (centered along width with width_padding)
hole_y = 0  # Centered along width unless offset is specified

# First hole: centered along width, near one end (use side_padding and width_padding)
first_hole_x = -length / 2 + side_padding
first_hole_y = 0  # Centered
result = result.faces(">Z").workplane().pushPoints([(first_hole_x, first_hole_y)]).hole(hole_dia)

# Second and third holes: near opposite end, symmetric along width (use left/right padding for X, width_padding for Y)
second_hole_x = length / 2 - right_padding
third_hole_x = length / 2 - left_padding
second_hole_y = width / 2 - width_padding
third_hole_y = -width / 2 + width_padding
result = result.faces(">Z").workplane().pushPoints([
    (second_hole_x, second_hole_y),
    (third_hole_x, third_hole_y)
]).hole(hole_dia)

# Move part so its base aligns with Z=0 (centered at Z = height / 2)
result = result.translate((0, 0, height / 2))

result.val().exportStl("MCTS_with_CoT.stl")