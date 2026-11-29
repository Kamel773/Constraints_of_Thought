import cadquery as cq
result = cq.Workplane('XY').rect(1.5, 1.2).extrude(0.15).faces('>Z').workplane().hole(0.675).pushPoints([(-0.6186, 0), (0.6186, 0)]).hole(0.1968)
result.val().exportStl('CTP.stl')