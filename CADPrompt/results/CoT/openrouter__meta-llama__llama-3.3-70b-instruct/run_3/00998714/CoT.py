from cadquery import cq

triangle = cq.Workplane('XY').polygon(3, 0.929516).extrude(1)
semicircle_diameter = (2/3) * 0.929516
result = (cq.Workplane('XY')
          .polygon(3, 0.929516)
          .faces('>Z').fillet(semicircle_diameter/2)
          .extrude(0.3))
result.val().exportStl('CoT.stl')