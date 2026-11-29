import cadquery as cq
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808
pass
center1 = (-offset / 2, 0)
center2 = (offset / 2, 0)
sketch = cq.Workplane('XY').moveTo(*center1).circle(large_radius).moveTo(*center2).circle(large_radius)
sketch = sketch.moveTo(*center1).circle(small_radius).moveTo(*center2).circle(small_radius)
result = sketch.extrude(extrude_height)
result.val().exportStl('MCTS_with_Const.stl')
