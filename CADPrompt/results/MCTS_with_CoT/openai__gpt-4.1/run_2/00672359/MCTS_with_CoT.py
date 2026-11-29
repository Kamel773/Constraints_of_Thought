import cadquery as cq

square_side = 0.32592
thickness = 0.023387

profile = (
    cq.Workplane("XY")
    .polyline([
        (-square_side/2, -square_side/2),
        (square_side/2, -square_side/2),
        (square_side/2, square_side/2),
        (-square_side/2, square_side/2),
        (-square_side/2, square_side/2 + square_side),
        (-square_side/2, square_side/2),
        (square_side/2, square_side/2),
        (-square_side/2, square_side/2 + square_side)
    ])
    .close()
)

result = profile.extrude(thickness)
result.val().exportStl("MCTS_with_CoT.stl")