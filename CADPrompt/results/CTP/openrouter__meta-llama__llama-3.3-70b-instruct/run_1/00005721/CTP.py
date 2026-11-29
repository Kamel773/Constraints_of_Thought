import cadquery as cq
result = (cq.Workplane()
       .polygon(3, 1.5)
       .extrude(0.0472)
       .edges()
       .fillet(0.01)
      )
result.val().exportStl('CTP.stl')