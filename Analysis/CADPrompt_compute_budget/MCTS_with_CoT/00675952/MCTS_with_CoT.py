import cadquery as cq
base = 1.49593
top = 0.910569
height = 0.382114
width = 0.589754
x_shift = 0.026423
p1 = (-base/2, -height/2)
p2 = (base/2, -height/2)
p3 = (top/2, height/2)
p4 = (-top/2, height/2)
trapezoid = cq.Workplane("XY").polyline([p1, p2, p3, p4]).close().translate((x_shift, 0, 0))
result = trapezoid.extrude(width)
result.val().exportStl("MCTS_with_CoT.stl")