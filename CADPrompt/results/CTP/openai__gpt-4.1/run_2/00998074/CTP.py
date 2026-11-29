import cadquery as cq

# Parameters
d_circle = 0.358436
r_circle = d_circle / 2
l_rect = 0.192347
w_rect = 0.592709
h_rect = 7 * w_rect
overlap = 0.02193
d_hole = 0.052367
r_hole = d_hole / 2
offset_hole = 0.048552
extrude_depth = 0.029536

# Calculate positions
rect_bottom = r_circle - overlap
rect_center_y = rect_bottom + h_rect / 2
hole_center_y = rect_center_y + h_rect / 2 - offset_hole

# Create 2D shapes
base = cq.Workplane('XY').circle(r_circle)
# Create rectangle as a wire in the same workplane
rect = cq.Workplane('XY').center(0, rect_center_y).rect(l_rect, h_rect)

# Union the two 2D wires (not solids)
shape_2d = base.union(rect, combine=True)

# Cut the hole
cut = cq.Workplane('XY').center(0, hole_center_y).circle(r_hole)
final_2d = shape_2d.cut(cut)

# Extrude
result = final_2d.extrude(extrude_depth)

# Export to STL
result.val().exportStl("CTP.stl")