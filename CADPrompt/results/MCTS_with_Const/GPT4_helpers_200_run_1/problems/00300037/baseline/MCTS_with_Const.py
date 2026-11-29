import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.055
extrude_height = 0.165929
sq_w = 0.126106
sq_h = 0.225664

# Create U-shape by making outer rectangle, extruding, then cutting extruded inner
outer = cq.Workplane("XY").rect(u_length, u_width).extrude(extrude_height)
inner = cq.Workplane("XY").rect(u_length - 2 * u_thickness, u_width - u_thickness).translate((0, u_thickness / 2, 0)).extrude(extrude_height)
u_sketch = outer.cut(inner)

# Add two squares at the bottom left and right, slightly overlapping the U's corners
sq_y = -u_width / 2 - (sq_h / 2) + 0.01
sq_x_left = -u_length / 2 + sq_w / 2 - 0.01
sq_x_right = u_length / 2 - sq_w / 2 + 0.01

left_sq = cq.Workplane("XY").center(sq_x_left, sq_y).rect(sq_w, sq_h).extrude(extrude_height)
right_sq = cq.Workplane("XY").center(sq_x_right, sq_y).rect(sq_w, sq_h).extrude(extrude_height)

result = u_sketch.union(left_sq).union(right_sq)

result.val().exportStl("MCTS_with_Const.stl")