import cadquery as cq
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808
center1 = (-offset / 2, 0)
center2 = (offset / 2, 0)
sketch = (
    cq.Workplane('XY')
    .moveTo(*center1).circle(large_radius)
    .moveTo(*center2).circle(large_radius)
    .moveTo(*center1).circle(small_radius)
    .moveTo(*center2).circle(small_radius)
)
solid = sketch.extrude(extrude_height)
# Cut the two smaller circles (holes) from the extruded main body
holes_2d = (
    cq.Workplane('XY')
    .moveTo(*center1).circle(small_radius)
    .moveTo(*center2).circle(small_radius)
)
holes = holes_2d.extrude(extrude_height + 0.001)
result = solid.cut(holes)
result.val().exportStl('MCTS_with_Const.stl')
