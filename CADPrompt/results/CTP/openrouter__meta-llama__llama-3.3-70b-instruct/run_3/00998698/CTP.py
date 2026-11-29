import cadquery as cq

cq.Workplane().rect(0.5, 0.433013).fillet(0.0625).extrude(0.125).faces('<Z').workplane().split(cq.Workplane().polygon(6, 0.25), [-0.25, 0, 0]).add(cq.Workplane().polygon(6, 0.25), [0.25, 0, 0]).val().exportStl('CTP.stl')