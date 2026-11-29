import cadquery as cq

# Dimensions
rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25
square_size = 0.25

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
)

# Calculate square cutout center position: centered horizontally, top edge at rectangle's top edge
y_top_edge = rect_height / 2
square_center_y = y_top_edge - square_size / 2

# Cut the square: on the top face, at the calculated position
result = (
    result
    .faces("+Y")
    .workplane()
    .center(0, square_center_y)
    .rect(square_size, square_size)
    .cutBlind(-extrude_depth)
)

# Export as STL
result.val().exportStl("MCTS.stl")