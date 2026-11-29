import cadquery as cq
result = (cq.Workplane('XY').rect(1.49973, 0.16071).circle(0.080357).extrude(0.05357) + cq.Workplane('XY').rect(1.49973, 0.16071).translate([1.49973/2-0.080357, 0]).circle(0.080357).extrude(0.05357))
result = result.faces('+Z').workplane().hole(0.0401785)
result = result.faces('+Z').workplane().hole(0.0401785, 0.05)
result.val().exportStl('CoV.stl')