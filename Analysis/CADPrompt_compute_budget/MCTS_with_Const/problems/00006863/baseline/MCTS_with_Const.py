import cadquery as cq

length = 0.66788
width = 0.75
height = 0.32847

result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width, centered=True)
    .extrude(height)
)

result.val().exportStl("MCTS_with_Const.stl")