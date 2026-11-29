from cadquery import cq

cq.Workplane("XY").box(0.747683, 0.747683, 0.747683).union(
    cq.Workplane("XY").rect(0.498375/2, 0.498375).extrude(0.747683).rotate((0,0,1),(0,0,0),45).translate((0.747683-0.498375, 0, 0))
).val().exportStl("CoT_RS.stl")