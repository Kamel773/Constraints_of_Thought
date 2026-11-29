import cadquery as cq
main_length = 0.982759
main_width = 0.124138
main_height = 0.827586
cut_length = 0.444828
cut_width = main_width
sketch = (
    cq.Sketch()
    .rect(main_length, main_width)
    .vertices().filter(lambda v: cq.Vector(v.X, v.Y).x <= 0 and cq.Vector(v.X, v.Y).y <= 0).rect(cut_length, cut_width, mode='s')
    .vertices().filter(lambda v: cq.Vector(v.X, v.Y).x >= 0 and cq.Vector(v.X, v.Y).y <= 0).rect(cut_length, cut_width, mode='s')
)
solid = cq.Workplane('XY').placeSketch(sketch).extrude(main_height)
result = solid.translate((0, 0, 0.077586))
result.val().exportStl("MCTS_with_Const.stl")