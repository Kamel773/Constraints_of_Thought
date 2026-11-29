import cadquery as cq
length = 1.5
width = 0.83721
height = 0.07849
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
    .translate((0, 0, -height/2))
)
result.val().exportStl("MCTS_with_CoT.stl")