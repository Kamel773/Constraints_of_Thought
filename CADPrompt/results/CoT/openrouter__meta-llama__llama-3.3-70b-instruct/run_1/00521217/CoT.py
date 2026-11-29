from cadquery import cq

cq.Workplane("XY").circle(29823).extrude(3.75018).union(
    cq.Workplane("XY").circle(29823).extrude(0.750036).translate((0,0,-0.750036))
).val().exportStl("CoT.stl")