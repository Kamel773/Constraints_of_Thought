import cadquery as cq
# Step 1: Sketch the parallelogram on the XY plane
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
parallelogram = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
)
# Step 2: Extrude the parallelogram to the specified height
solid = parallelogram.extrude(0.425326)
# Compute the bounding box of the parallelogram to find its center
bb = solid.val().BoundingBox()
center_x = (bb.xmin + bb.xmax) / 2
center_y = (bb.ymin + bb.ymax) / 2
# Step 3: Sketch the square on the top face, centered
square_width = 0.306589
square_height = 0.25874
square_center_x = center_x
square_center_y = center_y
square_origin_x = square_center_x - square_width/2
square_origin_y = square_center_y - square_height/2
hole_profile = (
    cq.Workplane("XY")
    .workplane(offset=0.425326)
    .center(square_center_x, square_center_y)
    .rect(square_width, square_height, forConstruction=False)
)
# Cut the square hole through the entire height (downward)
result = solid.cut(
    cq.Workplane("XY")
    .workplane(offset=0.425326)
    .center(square_center_x, square_center_y)
    .rect(square_width, square_height)
    .extrude(-0.425326)
)
result.val().exportStl("MCTS_with_CoT.stl")