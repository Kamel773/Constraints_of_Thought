import cadquery as cq
result = cq.Workplane('XY').rect(0.86802, 0.86802).extrude(0.152284)
result = result.edges('+Z').fillet(0.01)
result.val().exportStl('CoV.stl')