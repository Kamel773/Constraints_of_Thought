from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.95149, 0.15482)
       .extrude(0.11183)
       .edges("<Z")
       .fillet(0.01)
)
tot.val().exportStl("ToT.stl")