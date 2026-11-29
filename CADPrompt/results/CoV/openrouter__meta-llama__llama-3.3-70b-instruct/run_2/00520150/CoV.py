import cadquery as cq
result = (cq.Workplane('XY').rect(0.75, 0.75).extrude(0.1875)).union(cq.Workplane('XY').rect(0.1875, 0.75).translate((0.75-0.1875, 0, 0)).extrude(0.1875))
result.val().exportStl('CoV.stl')