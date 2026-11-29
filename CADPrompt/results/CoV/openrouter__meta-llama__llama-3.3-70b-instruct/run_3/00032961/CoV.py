import cadquery as cq

cq.Workplane('XY').rect(1.49973, 0.16071).fillet(0.080357).extrude(0.05357).faces('<Z').workplane().hole(0.0401785).val().exportStl('CoV.stl')