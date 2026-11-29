from cadquery import cq

d = 0.955953  # diameter of the cylinder
w = 0.295686  # width of the cylinder
offset = 0.698688  # offset for calculating trapezium height
base_length = 0.163062  # base length of the trapezium

t = cq.Workplane("XY").circle(d/2).extrude(w)
trapezium_height = d - offset
trapezium = (cq.Workplane("XY")
              .rect(base_length, trapezium_height, centered=True)
              .extrude(w)  # extrude to match the height of the cylinder
              .translate((0, (trapezium_height - base_length)/2, 0))
               )
t = t.cut(trapezium)
t = t.translate((0, w/2, -0.272116))
t.val().exportStl("MCTS.stl")