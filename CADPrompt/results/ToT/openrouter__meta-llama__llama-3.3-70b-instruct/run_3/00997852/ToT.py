from cadquery import cq

cq.Workplane("XY").rect(1.5, 0.153061).extrude(0.918367).union(
    cq.Workplane("XY").rect(1.43878, 0.841837).extrude(0.229592).translate((0, 0, 0.918367))
).val().exportStl("ToT.stl")