import cadquery as cq

cq.Workplane('XY').box(1.5, 1.2, 0.15).faces('+Z').workplane().hole(0.675/2).faces('+Z').workplane().hole(0.1968/2).faces('+Z').workplane().move((1.2/2) - 0.033 -0.1968/2, 0).hole(0.1968/2).faces('+Z').workplane().move(-(1.2/2) + 0.033 + 0.1968/2, 0).hole(0.1968/2).val().exportStl('CoV.stl')