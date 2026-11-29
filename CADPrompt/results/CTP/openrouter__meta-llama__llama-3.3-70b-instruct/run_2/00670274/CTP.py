import cadquery as cq
result = (cq.Workplane()
              .rect(0.908225, 0.333015)
              .extrude(0.006055)
              .faces('+Z')
              .fillet(0.001)
              .rect(0.090822, 0.090822)
              .cutBlind(0.006055))
result.val().exportStl('CTP.stl')