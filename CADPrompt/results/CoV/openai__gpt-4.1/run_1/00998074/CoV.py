import cadquery as cq

# Parameters
diameter_circle = 0.358436
rect_w = 0.192347
rect_h = 0.592709 * 7
rect_l = 0.592709  # Unused, can remove if not needed
overlap = 0.02193
hole_d = 0.052367
hole_offset = 0.048552
extrude_h = 0.029536

# Y positions
circle_center_y = 0
rect_bottom_y = (diameter_circle / 2) - overlap
rect_center_y = rect_bottom_y + rect_h / 2
rect_top_y = rect_bottom_y + rect_h
hole_center_y = rect_top_y - hole_offset

# First, create circle and extrude to solid
circle_solid = cq.Workplane('XY').circle(diameter_circle / 2).extrude(extrude_h)

# Create rectangle and extrude
rect_solid = (
    cq.Workplane('XY')
    .center(0, rect_center_y)
    .rect(rect_w, rect_h)
    .extrude(extrude_h)
)

# Union circle and rectangle solids
base = circle_solid.union(rect_solid)

# Cut the hole
result = base.cut(
    cq.Workplane('XY')
    .center(0, hole_center_y)
    .circle(hole_d / 2)
    .extrude(extrude_h)
)

# Export as STL
result.val().exportStl('CoV.stl')