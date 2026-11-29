import cadquery as cq

cq.Workplane = cq.Workplane
result = (cq.Workplane('XY')
              .rect(1.48234, 0.413495)
              .cut(cq.Workplane('XY').rect(0.147465, 0.183609).translate((1.48234 - 0.115044 - 0.147465, 0)))
              .cut(cq.Workplane('XY').rect(0.320737, 0.187173).translate((0.101171, 0)))
              ).extrude(0.039009)
result = result.translate((0.008832, 0, 0.039009 / 2))
result.val().exportStl('CTP.stl')