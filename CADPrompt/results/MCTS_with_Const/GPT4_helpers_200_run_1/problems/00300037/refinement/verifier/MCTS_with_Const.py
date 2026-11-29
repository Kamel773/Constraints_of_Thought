import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.055
extrude_height = 0.165929
sq_w = 0.126106
sq_h = 0.225664
overlap = 0.01

x0 = -u_length/2
x1 = x0 + u_thickness
x2 = -x1
x3 = u_length/2
y0 = -u_width/2
y1 = y0 + u_thickness
y2 = u_width/2

u_path = [
    (x0, y0),
    (x0, y2),
    (x3, y2),
    (x3, y0),
    (x2, y0),
    (x2, y1),
    (x1, y1),
    (x1, y0),
    (x0, y0)
]

u_sketch = cq.Workplane("XY").polyline(u_path).close().extrude(extrude_height)

sq_left_x = x0 + sq_w/2 - overlap
sq_y = y0 - sq_h/2 + overlap
sq_right_x = x3 - sq_w/2 + overlap

left_sq = cq.Workplane("XY").center(sq_left_x, sq_y).rect(sq_w, sq_h).extrude(extrude_height)
right_sq = cq.Workplane("XY").center(sq_right_x, sq_y).rect(sq_w, sq_h).extrude(extrude_height)

total = u_sketch.union(left_sq).union(right_sq)

result = total

result.val().exportStl("MCTS_with_Const.stl")
