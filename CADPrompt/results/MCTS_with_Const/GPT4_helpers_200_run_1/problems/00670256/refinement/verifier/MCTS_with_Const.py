import cadquery as cq
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063
# Create outer box
outer = cq.Workplane('XY').box(length, width, height)
# Internal box size
inner_length = length - 2 * padding
inner_width = width - 2 * padding
# Cut inner box (extrude a bit more to ensure clean cut)
pipe = outer.cut(
    cq.Workplane('XY').box(inner_length, inner_width, height + 0.02)
)
# Rotate 90 degrees around x-axis
result = pipe.rotate((0, 0, 0), (1, 0, 0), 90)
result.val().exportStl("MCTS_with_Const.stl")
