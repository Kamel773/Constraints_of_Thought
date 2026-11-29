import cadquery as cq

circle_diameter = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7
rect_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_from_top = 0.048552
extrude_depth = 0.029536

circle_radius = circle_diameter / 2
rect_bottom_y = circle_radius - rect_overlap
rect_center_y = rect_bottom_y + rect_length / 2
rect_center_x = 0
hole_center_y = rect_center_y + (rect_length / 2) - hole_offset_from_top
hole_center_x = 0

# Create base shape (circle and rectangle combined into a single profile, then extruded)
result = (
    cq.Workplane("XY")
    .circle(circle_radius)
    .rect(rect_width, rect_length, centered=True).translate((rect_center_x, rect_center_y, 0))
    .combine()
    .extrude(extrude_depth)
)

# Add hole
result = (
    result.faces(">Z").workplane()
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_Const.stl")