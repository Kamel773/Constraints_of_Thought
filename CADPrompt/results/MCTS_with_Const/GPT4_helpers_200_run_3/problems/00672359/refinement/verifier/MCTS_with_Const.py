import cadquery as cq

square_side = 0.32592
extrude_height = 0.023387

points = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (square_side + square_side, square_side),
    (square_side, square_side),
    (0, square_side),
    (0, 0)
]

profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(square_side, 0)
    .lineTo(square_side, square_side)
    .lineTo(square_side + square_side, square_side)
    .lineTo(0, square_side)
    .close()
)

result = profile.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
