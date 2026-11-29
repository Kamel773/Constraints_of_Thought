import cadquery as cq

cq.Workplane('XY').rect(0.848067, 0.197368).fillet(0.157782/2).fillet(0.196626/2).extrude(0.1).faces('<Z').hole(0.094737/2).val().exportStl('CoV.stl')