import cadquery as cq

cq.Workplane("XY")
result = (cq.Workplane("XY")
             .rect(0.75, 0.5)
             .faces(">Z")  # The faces() method is used to select the face(s) of the solid.
             .fillet(0.01)  # The fillet() method is then used to apply a fillet to the selected face(s).
             )

cutout = (cq.Workplane("XY")
             .rect(0.25, 0.25)
             .center(0.375, 0)
             )

cutout = cutout.extrude(0.25)

result = result.cut(cutout)
result = result.extrude(0.25)

result.val().exportStl("CoV.stl")