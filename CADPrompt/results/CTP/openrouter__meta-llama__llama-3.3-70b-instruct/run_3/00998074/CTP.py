import cadquery as cq
result = cq.Workplane('XY').circle(0.358436 / 2).extrude(0.029536)
result = result.faces('+Z').workplane().rect(0.192347, 0.592709).extrude((7 * 0.592709) - 0.02193)
result = result.faces('>Z').workplane().center(0, (7 * 0.592709) / 2 - 0.048552).circle(0.052367 / 2).cutThruAll()
result.val().exportStl('CTP.stl')