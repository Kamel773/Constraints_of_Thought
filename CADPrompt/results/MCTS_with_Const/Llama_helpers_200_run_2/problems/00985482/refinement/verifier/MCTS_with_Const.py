import cadquery as cq

dimensions = {
    "length": 0.75,
    "width": 0.340821,
    "height": 0.031444,
    "right_margin": 0.16366,
    "left_margin": 0.117823,
    "offset": 0.047166
}

trap = (cq.Workplane("XY")
   .rect(dimensions['length'], dimensions['width'] - dimensions['right_margin'] - dimensions['left_margin'])
   .extrude(dimensions['height'])
       )

trap = trap.faces().fillet(0.01)

hole = (cq.Workplane("XY")
    .rect((dimensions['length'] - 2 * dimensions['offset']), ((dimensions['width'] - dimensions['right_margin'] - dimensions['left_margin']) - 2 * dimensions['offset']))
       .extrude(dimensions['height'])
        )

hole = hole.faces().fillet(0.01)

result = trap - hole

result.val().exportStl("MCTS_with_Const.stl")