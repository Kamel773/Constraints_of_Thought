import cadquery as cq

cq.Workplane('XY').cylinder(0.375, 0.75).faces('<Z').hole(0.1875).faces('<Z').hole(0.1125).translate((0.24375, 0, 0)).faces('<Z').hole(0.1125).translate((-0.121875, 0.211125, 0)).faces('<Z').hole(0.1125).translate((-0.121875, -0.211125, 0)).val().exportStl('CoV.stl')