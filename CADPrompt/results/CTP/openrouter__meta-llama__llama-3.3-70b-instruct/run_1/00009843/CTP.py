import cadquery as cq
result = (cq.Workplane('XY').rect(1.40217, 0.062517).extrude(0.75)
           .union(cq.Workplane('XY').translate((0, 0, 0.75)).rect(1.27174, 0.103421).extrude(0.75))
           .union(cq.Workplane('XY').translate((0, 0, 1.5)).rect(1.33696, 1.23696).extrude(0.75))
           ).val()
result.exportStl('CTP.stl')