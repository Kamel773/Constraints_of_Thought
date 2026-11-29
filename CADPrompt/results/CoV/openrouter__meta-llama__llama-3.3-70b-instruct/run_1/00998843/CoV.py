import cadquery as cq

cq.Workplane("XY").box(0.5, 0.75, 0.15).union(cq.Workplane("XY").moveTo(0.5 - 0.35 / 2, 0).box(0.35, 0.5, 0.15)).faces(">Z").hole(0.1).translate(((-0.5 /2 +0.35 / 4), (0.75 / 2 + 0.35 / 2 - 0.5 / 2), (-0.15 / 2))).val().exportStl("CoV.stl")