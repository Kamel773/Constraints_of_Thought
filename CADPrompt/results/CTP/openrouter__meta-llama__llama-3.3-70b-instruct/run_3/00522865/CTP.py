import cadquery as cq
result = cq.Workplane('XY').rect(1.5, 1.2).extrude(0.147638).faces('<Z').rect(0.975, 0.675).cutBlind(-0.11811).workplane(offset=0.147638).rect(1.25274, 0.982742).extrude(0.041339).workplane(offset=0.188339).rect(0.059055, 0.11811).extrude(0.088583).translate((0, 0, -0.073819)).mirror('XY', (0.390573, 0.314204, 0))
result.val().exportStl('CTP.stl')