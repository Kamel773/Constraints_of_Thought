import cadquery as cq

cq.Workplane('XY').box(1.5, 0.017559, 0.546823).faces('+Z').hole(0.301003/2).at((0.446488, 0.05167, 0)).faces('+Z').hole(0.301003/2).at((0.446488 + 0.301003 + 0.050167, 0.05167, 0)).faces('+Z').hole(0.301003/2).at((0.446488 + 2*(0.301003 + 0.050167), 0.050167, 0)).rotate(cq.Vector(0,0,1), 180).val().exportStl('CoV.stl')