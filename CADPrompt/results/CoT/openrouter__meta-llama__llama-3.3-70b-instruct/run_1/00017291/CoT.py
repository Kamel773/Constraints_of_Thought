from cadquery import cq

cube = cq.Workplane("XY").rect(0.747683, 0.747683).extrude(0.747683)
prism = (cq.Workplane("XY")
           .polygon(3, 0.498375)
           .extrude(0.747683))

assembly = cube.union(prism.translate((0.124654, 0.124654, 0)))

result = assembly.val().exportStl("CoT.stl")