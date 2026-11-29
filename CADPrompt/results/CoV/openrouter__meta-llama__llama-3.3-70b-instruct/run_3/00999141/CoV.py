import cadquery as cq
result = cq.Workplane('XY').polyline([(0.3140515, -0.722001), (0.3140515 + 0.009237, -0.722001), (0.3140515 + 0.009237 + 0.1200785, 0), (0.3140515 + 0.009237 - 0.1200785, 0), (0.3140515, -0.722001)]).close().extrude(0.011084)
result = result.translate((-0.018474, 0, 0))
result.val().exportStl('CoV.stl')