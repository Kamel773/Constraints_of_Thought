from cadquery import cq

cq.Workplane('XY').rect(1.49973, 0.16071).fillet(0.080357/2).edges('|Z').fillet(0.16071/2).extrude(0.05357).faces('>Z').hole(0.080357/2).faces('<Z').hole(0.080357/2).val().exportStl('CoT.stl')