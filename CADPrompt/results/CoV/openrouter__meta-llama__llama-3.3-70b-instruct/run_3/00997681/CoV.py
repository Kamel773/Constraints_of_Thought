import cadquery as cq
result = cq.Workplane('XY').rect(0.058594, 0.75).extrude(0.216797)
result = result.fillet(0.01)
result.val().exportStl('CoV.stl')