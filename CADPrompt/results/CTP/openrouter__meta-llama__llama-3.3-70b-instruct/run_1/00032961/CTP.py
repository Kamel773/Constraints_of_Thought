import cadquery as cq

result = (cq.Workplane()
            .rect(1.49973, 0.16071)
            .extrude(5357)
            .faces('>Z')
            .fillet(0.1)
            .hole(0.0401785, 0.075))

result.val().exportStl('CTP.stl')