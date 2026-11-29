import cadquery as cq

cq.Workplane('XY').rect(0.75, 0.015).union(cq.Workplane('XY').rect(0.15, 0.015).translate((0, 0.75 - 0.15, 0)).extrude(0.3)).extrude(0.3).val().exportStl('CoV.stl')