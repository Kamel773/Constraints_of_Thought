import cadquery as cq
result = cq.Workplane('XY').rect(1.5, 1.37143).extrude(0.078171)
result = result.faces('<Z').workplane().center(0.685714, 0).rect(0.085714, 0.078171).cutThruAll()
result.val().exportStl('CoV.stl')