import cadquery as cq
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326
parallelogram = cq.Workplane("XY").polyline(parallelogram_pts).close().extrude(height)
bb = parallelogram.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
sq_w = 0.306589
sq_h = 0.25874
hole = (
    parallelogram.faces("+Z")
    .workplane(origin=(center_x, center_y, height))
    .rect(sq_w, sq_h)
    .cutBlind(-height)
)
hole.val().exportStl("MCTS_with_CoT.stl")