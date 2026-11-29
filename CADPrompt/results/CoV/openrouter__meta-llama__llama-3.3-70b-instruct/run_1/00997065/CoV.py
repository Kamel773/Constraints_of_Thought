import cadquery as cq

cq.Workplane('XY').rect(1.1056, 1.22951).extrude(0.122951).fillet(0.1).val().exportStl('CoV.stl')