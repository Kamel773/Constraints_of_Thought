import cadquery as cq
result = (cq.Workplane('XY').rect(1.5, 1.5).extrude(0.00265)).cut((cq.Workplane('XY').rect(1.5 - 2 * 0.17649, 1.5 - 2 * 0.17649).translate((0.17649, 0.17649))).extrude(0.00265))
result.val().exportStl('CTP.stl')