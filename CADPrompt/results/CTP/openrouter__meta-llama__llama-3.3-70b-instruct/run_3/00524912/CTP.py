import cadquery as cq
result = cq.Workplane('XY').rect(0.416808, 033235).extrude(0.75).union(cq.Workplane('YZ').rect(0.065736, 0.211685).rotate(cq.Vector(0,0,1),90).translate((0, 0.033235/2 + 0.0065309, 0)).extrude(0.411987))
result.val().exportStl('CTP.stl')