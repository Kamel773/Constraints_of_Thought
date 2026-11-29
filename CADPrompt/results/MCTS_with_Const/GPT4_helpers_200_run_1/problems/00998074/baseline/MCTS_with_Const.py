import cadquery as cq

circle_diameter = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = 0.592709 * 7
overlap = 0.02193
hole_diameter = 0.052367
hole_edge_dist = 0.048552
extrude_depth = 0.029536

circle_radius = circle_diameter / 2
rect_bottom_y = circle_radius - overlap
rect_left_x = -rect_length / 2
rect_top_y = rect_bottom_y + rect_height
hole_center_y = rect_top_y - hole_edge_dist - hole_diameter / 2
hole_center_x = 0

wp = cq.Workplane("XY")

profile = (
    wp.circle(circle_radius)
      .moveTo(rect_left_x, rect_bottom_y)
      .rect(rect_length, rect_height, centered=False)
)

solid = profile.extrude(extrude_depth)

hole = (
    cq.Workplane("XY")
      .center(hole_center_x, hole_center_y)
      .circle(hole_diameter/2)
      .extrude(extrude_depth*2)
)

result = solid.cut(hole)

result.val().exportStl("MCTS_with_Const.stl")