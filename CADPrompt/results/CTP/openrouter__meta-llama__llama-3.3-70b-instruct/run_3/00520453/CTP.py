import cadquery as cq
result = cq.Workplane('XY').polygon(3, 0.475745).extrude(0.11183)
result.val().exportStl('CTP.stl')