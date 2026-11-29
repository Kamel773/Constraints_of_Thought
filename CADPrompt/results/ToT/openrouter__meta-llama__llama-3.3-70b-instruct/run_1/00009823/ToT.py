from cadquery import cq

tot = (cq.Workplane("XY")
    .polygon(6, 1.5)
    .extrude(0.016238)
     )

tot.val().exportStl("ToT.stl")