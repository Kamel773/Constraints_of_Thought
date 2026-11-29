import cadquery as cq

cq.Workplane("XY").box(1.5, 1.02857, 0.17143).faces(">Z").workplane().hole(0.478, 0.263507, 0.219429).faces(">Z").workplane().hole(0.478, 0.263507, 0.80914).faces(">Z").workplane().hole(0.0478, 1.23649, 0.219429).faces(">Z").workplane().hole(0.0478, 1.23649, 0.80914).val().exportStl("CoV.stl")