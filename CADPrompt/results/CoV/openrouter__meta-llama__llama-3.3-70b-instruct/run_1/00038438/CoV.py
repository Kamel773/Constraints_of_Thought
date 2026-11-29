import cadquery as cq
result = cq.Workplane('XY').polygon(4, 0.375).extrude(0.75).fillet(0.11438)
result.val().exportStl('CoV.stl')