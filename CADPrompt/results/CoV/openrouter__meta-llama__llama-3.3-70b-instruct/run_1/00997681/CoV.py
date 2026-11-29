import cadquery as cq

cq.Workplane('XY').rect(0.058594, 0.75).extrude(0.216797).fillet(0.05).val().exportStl('CoV.stl')