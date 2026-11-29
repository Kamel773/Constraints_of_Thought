import cadquery as cq

result = cq.Workplane("XY").circle(0.358436/2)
result = result.faces("<Z").workplane().rect(0.192347, 0.592709, mode="s").translate((0,21.93- 0.592709/2))
result = result.faces("<Z").workplane().move(0, 0.592709*7 - 0.048552).circle(0.052367/2).cutThruAll()
result = result.extrude(0.029536)
result.val().exportStl("CoV.stl")