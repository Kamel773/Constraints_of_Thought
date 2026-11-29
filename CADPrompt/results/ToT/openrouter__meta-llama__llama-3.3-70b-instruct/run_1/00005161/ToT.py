from cadquery import cq

cq.Workplane("XY").circle(0.192635 / 2).extrude(0.256849).union(
    cq.Workplane("XY").circle(0.1284245 / 2).extrude(0.493151).translate((0, 0, 0.256849))
).val().exportStl("ToT.stl")