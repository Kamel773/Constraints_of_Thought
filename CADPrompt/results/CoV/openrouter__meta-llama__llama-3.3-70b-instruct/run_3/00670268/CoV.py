import cadquery as cq
result = cq.Workplane('XY').circle(0.235169).extrude(0.75)
result = result.faces('<Z').workplane().center(0, -0.247881).circle(0.076271).extrude(-0.082627)
result = result.faces('<Z').workplane().center(0, -0.247881).circle(0.037991).extrude(-0.190678)
result = result.rotate((0, 0, 1), (0, 1, 0), -90)
result.val().exportStl('CoV.stl')