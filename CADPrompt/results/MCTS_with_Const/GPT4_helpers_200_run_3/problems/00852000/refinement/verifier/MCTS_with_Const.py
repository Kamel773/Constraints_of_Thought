import cadquery as cq
length = 0.830095
width = 0.830095
height = 0.1703531
pocket_length = 0.676879
pocket_width = 0.676879
pocket_depth = 0.105467
bottom_circ_dia = 0.327945
bottom_circ_height = 0.105467
corner_circ_dia = 0.25606
corner_circ_height = 0.094448
result = cq.Workplane("XY").rect(length, width).extrude(height)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").rect(pocket_length, pocket_width).cutBlind(pocket_depth)
result = result.faces("-Z").workplane(centerOption="CenterOfMass").circle(bottom_circ_dia / 2).extrude(bottom_circ_height)
corner_offset = (length / 2) - (corner_circ_dia / 2) - 1e-6
corner_centers = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]
wp = result.faces("<Z").workplane(centerOption="CenterOfMass")
wp = wp.pushPoints(corner_centers).circle(corner_circ_dia / 2)
result = wp.extrude(corner_circ_height, combine=True)
result.val().exportStl("MCTS_with_Const.stl")