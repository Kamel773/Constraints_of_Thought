import cadquery as cq
result = (cq.Workplane()
            .rect(0.495408, 0.744939)
            .extrude(-0.233091)
            .faces('>Z')
            .fillet(0.1)
            .rect(0.148743, 0.744939)
            .cutThruAll())
result.val().exportStl('CTP.stl')