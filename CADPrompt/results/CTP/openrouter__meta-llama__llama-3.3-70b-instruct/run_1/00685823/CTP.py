import cadquery as cq

cq.Workplane('XY').rect(0.334211, 0.668421).extrude(0.668421).faces('>Z').cut(cq.Workplane('XY').moveTo(0.334211-0.13125, 0.668421-0.13125).circle(0.13125).extrude(0.668421)).val().exportStl('CTP.stl')