import cadquery as cq

cq.Workplane().polygon(3, 1.5).extrude(0.25).faces().fillet(0.1).val().exportStl('CTP.stl')