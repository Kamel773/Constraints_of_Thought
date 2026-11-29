import cadquery as cq
result = cq.Workplane('XY').rect(1.5, 1.5 * 2/3).extrude(0.078171).faces('>Z').workplane().rect(0.085714, 0.078171).center(0.685714, 0).cutThruAll()
result.val().exportStl('CTP.stl')