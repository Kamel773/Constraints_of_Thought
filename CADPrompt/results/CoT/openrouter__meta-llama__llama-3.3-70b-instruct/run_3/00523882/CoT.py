from cadquery import cq

cq.Workplane("XY").rect(1.11043, 1.0011).extrude(0.625913).union(
    cq.Workplane("XY").rect(0.55953, 1.0011).extrude(0.625913).translate((0, 0, 0.625913))
).union(
    cq.Workplane("XY").rect(1.27908, 0.201835).extrude(0.75).translate((0.5, -0.4, 0)).rotate(cq.Vector(0, 0, 1), 45)
).val().exportStl("CoT.stl")