import cadquery as cq

circle_diam = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7
rect_overlap = 0.02193
hole_diam = 0.052367
hole_offset_from_top = 0.048552
extrude_depth = 0.029536

circle_radius = circle_diam / 2
rect_bottom_y = circle_radius - rect_overlap
rect_top_y = rect_bottom_y + rect_height
rect_center_y = rect_bottom_y + rect_height / 2
hole_center_y = rect_top_y - hole_offset_from_top
hole_center_x = 0

profile = (
    cq.Workplane("XY")
    .circle(circle_radius)
    .rect(rect_length, rect_height, centered=(True, False)).translate((0, rect_center_y))
)

solid = profile.extrude(extrude_depth)
solid = solid.faces(">Z").workplane().center(hole_center_x, hole_center_y).hole(hole_diam)
solid.val().exportStl("MCTS_with_CoT.stl")