import cadquery as cq

circle_diameter = 0.358436
circle_radius = circle_diameter / 2
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7
rect_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_from_top = 0.048552
extrude_depth = 0.029536

rect_bottom_y = circle_radius - rect_overlap
rect_center_y = rect_bottom_y + rect_length / 2
rect_center_x = 0

base = cq.Workplane("XY").circle(circle_radius)
rect = cq.Workplane("XY").center(rect_center_x, rect_center_y).rect(rect_width, rect_length)

base_solid = base.extrude(extrude_depth)
rect_solid = rect.extrude(extrude_depth)
solid = base_solid.union(rect_solid)

hole_center_y = rect_bottom_y + rect_length - hole_offset_from_top
hole_center_x = 0
solid = solid.faces(">Z").workplane(centerOption="CenterOfBoundBox").center(hole_center_x, hole_center_y).hole(hole_diameter)

result = solid
result.val().exportStl("MCTS_with_Const.stl")