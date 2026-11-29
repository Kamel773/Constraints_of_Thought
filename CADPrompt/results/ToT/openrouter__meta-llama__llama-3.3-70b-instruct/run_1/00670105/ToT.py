from cadquery import cq

tot = (cq.Workplane("XY")
     .rect(0.477273, 0.2727275)
     .extrude(0.75)
     .faces(">Z")
     .workplane(centerOption="CenterOfMass")
     .moveTo(0.204545/2, 0)
     .lineTo(-0.204545/2, 0)
     .lineTo(0, -0.2727275)
     .close()
     .extrude(0.75, combine=True)
)

tot.val().exportStl("ToT.stl")