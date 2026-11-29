import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568
square_width = rect_width
square_length = rect_length / 16  # 0.040483
square_height = rect_height / 3  # 0.008523

# Create the main rectangle body
result = cq.Workplane("XY").box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Calculate square center positions (on the short edges, centered on width)
half_length = rect_length / 2
square_offset = square_length / 2
square_z = rect_height  # Place squares on top face

# Left square center (at x = -half_length, y = 0, on top face)
square1_center_x = -half_length + square_offset
# Right square center (at x = +half_length, y = 0, on top face)
square2_center_x = half_length - square_offset

for x in [square1_center_x, square2_center_x]:
    result = result.union(
        cq.Workplane("XY")
        .center(x, 0)
        .workplane(offset=rect_height)
        .rect(square_length, square_width, centered=True)
        .extrude(square_height)
    )

result.val().exportStl("MCTS_with_CoT.stl")