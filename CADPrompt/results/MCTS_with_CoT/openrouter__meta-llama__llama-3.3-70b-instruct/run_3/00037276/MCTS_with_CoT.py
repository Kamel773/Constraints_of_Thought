import cadquery as cq
large_diameter = 0.485133
small_diameter = 0.157385
total_length = 0.993343
large_radius = large_diameter / 2
small_radius = small_diameter / 2
distance = total_length - large_radius - small_radius
sketch = cq.Sketch('XY')
sketch.circle((0,0), large_radius)
sketch.circle((large_radius + distance, 0), small_radius)
line1 = sketch.line((large_radius, 0), (large_radius + distance, small_radius), forConstruction=True)
line2 = sketch.line((large_radius, 0), (large_radius + distance, -small_radius), forConstruction=True)
tangent1 = sketch.tangent(line1, large_radius)
tangent2 = sketch.tangent(line2, large_radius)
sketch.line(tangent1[1], (tangent1[1][0] + distance, tangent1[1][1]))
sketch.line(tangent2[1], (tangent2[1][0] + distance, tangent2[1][1]))
result = sketch.extrude(0.243343)
result.val().exportStl("MCTS_with_CoT.stl")