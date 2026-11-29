import cadquery as cq

cq.Workplane
result = (cq.Workplane("XY")
              .moveTo(-0.595715, -0.428571)
              .lineTo(0.595715, -0.428571)
              .lineTo(0, 0.85714)
              .close()
              .extrude(0.085714)
              .faces("<Z").fillet(0.01)  # Decrease the fillet radius
              .faces(">Z").workplane()
              .moveTo(-0.05, -0.025)
              .rect(0.1, 0.05)
              .cutThruAll()
              .faces("<Z").workplane()
              .circle(0.05)
              .cutThruAll())

result = result.val()
result.exportStl("CTP.stl")