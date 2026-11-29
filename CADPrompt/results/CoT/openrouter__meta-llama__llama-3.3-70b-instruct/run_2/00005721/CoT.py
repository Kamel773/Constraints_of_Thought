from cadquery import cq

t = (cq.Workplane("XY")
    .moveTo(0.75, -0.365565)
    .lineTo(0.75, 0.365565)
    .lineTo(-0.75, 0.365565)
    .lineTo(-0.75, -0.365565)
    .close()
    .extrude(0.00472))

t.val().exportStl("CoT.stl")