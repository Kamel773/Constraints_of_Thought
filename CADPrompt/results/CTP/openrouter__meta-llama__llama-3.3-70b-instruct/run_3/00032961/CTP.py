import cadquery as cq

result = (cq.Workplane('XY')
            .rect(1.49973, 0.16071)
            .extrude(0.05357)
            .faces('>Z').fillet(0.080357/2)
            .hole(0.080357)
            .faces('<Z').hole(0.080357)
            ).val().exportStl('CTP.stl')