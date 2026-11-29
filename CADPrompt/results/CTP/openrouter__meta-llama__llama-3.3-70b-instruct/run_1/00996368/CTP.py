import cadquery as cq
result = cq.Workplane('XY').rect(0.399631, 91591).extrude(0.133054)
semi_hexagon = cq.Workplane('XY').moveTo(0, 0).lineTo(0.188808, 0).lineTo(0.188808, 0.133054).lineTo(0, 0.133054).close()
result = result.faces().filter(lambda f: f.Center().x > 0).fillet(0.01)
result = result.union(semi_hexagon.extrude(-0.399631*2/3))
result.val().exportStl('CTP.stl')