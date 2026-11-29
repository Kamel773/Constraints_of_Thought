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
# Rectangle is vertical (long dimension in Y), width is X, length is Y
y_circle_center = 0
# The rectangle's bottom should overlap the top of the circle by rect_overlap
rect_bottom_y = circle_radius - rect_overlap
rect_center_y = rect_bottom_y + rect_length / 2
rect_center_x = 0

# Start sketch: draw circle, then rectangle at correct position
sketch = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(circle_radius)
    .center(0, rect_center_y)
    .rect(rect_width, rect_length, centered=True)
)

# Extrude the closed profile
result = sketch.extrude(extrude_depth)

# Determine position of the hole: from rectangle's top edge, in Y
top_of_rectangle_y = rect_center_y + rect_length / 2
hole_center_y = top_of_rectangle_y - hole_offset_from_top
hole_center_x = 0

# Add hole through the thickness
result = (
    result.faces(">Z").workplane()
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_Const.stl")
