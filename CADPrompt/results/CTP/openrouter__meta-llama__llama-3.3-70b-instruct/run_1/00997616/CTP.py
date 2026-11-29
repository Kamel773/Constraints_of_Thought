import cadquery as cq

doc = cq.Workplane('XY')
result = (doc
               .rect(1.30586, 0.616516)
               .extrude(0.023051)
               .faces('+Z')
               .fillet(0.019678)
               .faces('>Z').wires()
               .add(doc.moveTo(0, 0.616516).lineTo(1.30586 / 2, 1.25576).lineTo(1.30586, 0.616516).close())
               .cut(doc.moveTo(0, 0).lineTo(0.019678, 0.101205).lineTo(0.019678, 0).lineTo(0, 0).close())
               .cut(doc.moveTo(1.30586 - 0.019678, 0).lineTo(1.30586, 0.101205).lineTo(1.30586, 0).lineTo(1.30586 - 0.019678, 0).close())
               .rotate((0, 0, 1), -90)
               .translate((0.605354, -0.75, 0)))
result.val().exportStl('CTP.stl')