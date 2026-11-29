import cadquery as cq
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326
square_w = 0.306589
square_h = 0.25874
parallelogram = cq.Workplane("XY").polyline(parallelogram_pts).close().extrude(height)
bb = parallelogram.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
square_center_x = center_x
square_center_y = center_y
result = parallelogram.faces(">Z").workplane(origin=(square_center_x, square_center_y, height)).rect(square_w, square_h, centered=True).cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")
