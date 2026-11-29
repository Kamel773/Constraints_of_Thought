import cadquery as cq

cq.Workplane('XY').rect(1.5, 1.5).fillet(0.157235).extrude(0.655147).faces('<Z').workplane().rect(1.44759, 1.44759).fillet(0.13103).cutThruAll().translate((0, 0, -0.655147/2)).val().exportStl('CoV.stl')