import cadquery as cq

result = (cq.Workplane('XY').rect(0.982759, 0.124138)
           .cut(cq.Workplane('XY').rect(0.444828, 0.124138).translate((-0.982759/2 + 0.444828/2, -0.124138/2, 0)))
           .cut(cq.Workplane('XY').rect(0.444828, 0.124138).translate((0.982759/2 - 0.444828/2, -0.124138/2, 0)))
           .extrude(0.827586)
           .translate((0, 0, 0.077586)))
result.val().exportStl('CTP.stl')