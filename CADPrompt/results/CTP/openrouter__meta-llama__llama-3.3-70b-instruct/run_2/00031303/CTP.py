import cadquery as cq

result = (cq.Workplane('XY')
              .rect(0.75, 0.75)
              .extrude(-0.75)
              .edges('|Z')
              .fillet(0.1)  # reduced fillet radius to 0.1
              .workplane(offset=0.75)
              .circle(0.375)
              .extrude(0.16071)
              .cut(cq.Workplane('XY').circle(0.133929).extrude(0.16071))
              )
result.val().exportStl('CTP.stl')