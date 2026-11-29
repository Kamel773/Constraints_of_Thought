import cadquery as cq

width = 0.333333
height = 0.083333
length = 0.666667
thickness = 0.083333

profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(width, 0)
    .lineTo(width, thickness)
    .lineTo(thickness, thickness)
    .lineTo(thickness, length)
    .lineTo(0, length)
    .close()
)

result = profile.extrude(height)

result.val().exportStl("MCTS_with_Const.stl")
