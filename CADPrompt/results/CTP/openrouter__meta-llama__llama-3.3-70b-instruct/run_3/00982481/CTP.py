import cadquery as cq

cq.Workplane().cylinder(0.681818 / 2, 0.681818).union(cq.Workplane('XY').moveTo(0, 0).moveTo(0, 0.681818 - 0.252273).cylinder(1.5 / 2, 0.252273)).val().exportStl('CTP.stl')