import cadquery as cq

# Parameters
rect_width = 0.75
rect_height = 0.5
depth = 0.25
square_size = 0.25

# 1. Sketch and extrude the base rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(depth)
)

# 2. Position the square cutout so its top edge is centered with the rectangle's top edge
square_center_y = (rect_height / 2) - (square_size / 2)

# 3. Create the square cutout as a solid and cut it from the base
cutout = (
    cq.Workplane("XY")
    .center(0, square_center_y)
    .rect(square_size, square_size)
    .extrude(depth)
)

result = result.cut(cutout)

# 4. Export the result as STL
result.val().exportStl("MCTS.stl")