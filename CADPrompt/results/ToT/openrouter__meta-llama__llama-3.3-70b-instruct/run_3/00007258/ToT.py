from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.19091, 0.01705)
       .extrude(0.75)
       )

tot.val().exportStl("ToT.stl")