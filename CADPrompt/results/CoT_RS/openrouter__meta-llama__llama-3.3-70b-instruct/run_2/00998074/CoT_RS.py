from cadquery import cq

cq.Workplane('XY').circle(0.358436 / 2)
rectangle = cq.Workplane('XY').rect(0.192347, 0.592709)
rectangle = rectangle.translate((0, -0.358436 / 2 + 0.02193))
hole = cq.Workplane('XY').circle(0.052367 / 2).translate((0, 0.592709 - 0.048552))
sketch = cq.Workplane('XY').circle(0.358436 / 2).union(rectangle).cut(hole)
result = sketch.extrude(0.029536)
result.val().exportStl("CoT_RS.stl")