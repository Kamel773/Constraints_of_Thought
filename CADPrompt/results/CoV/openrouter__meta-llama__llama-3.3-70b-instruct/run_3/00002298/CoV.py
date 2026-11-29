import cadquery as cq
result = cq.Workplane('XY').box(0.75, 0.28043, 0.02045)
result = result.faces('<Z').workplane().rect(0.318403, 0.157741).center(0.75/2, 0.28043/2 + 0.021963)
result = result.extrude(-0.02045, combine=False)
result = result.rotate(cq.Vector(1, 0, 0), 90)
result.val().exportStl('CoV.stl')