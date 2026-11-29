import cadquery as cq
result = cq.Workplane('XY').circle(0.75).extrude(0.010714).cut(cq.Workplane('XY').circle(0.578571).extrude(0.010714))
result = result.faces('>Z').workplane().moveTo(0.628571, 0).circle(0.0527145).cutThruAll().moveTo(0.314286, 0.54381).circle(0.0527145).cutThruAll().moveTo(-0.628571, 0).circle(0.0527145).cutThruAll()
result = result.rotate(cq.Vector(0,0,1), 90)
result.val().exportStl('CTP.stl')