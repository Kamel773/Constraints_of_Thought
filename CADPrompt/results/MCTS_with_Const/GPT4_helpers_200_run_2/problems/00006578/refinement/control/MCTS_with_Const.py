import cadquery as cq

length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_length = 0.263507
inset_width = 0.219429

result = cq.Workplane('XY').box(length, width, height)
hole_x = (length / 2) - inset_length
hole_y = (width / 2) - inset_width
hole_positions = [
    ( hole_x,  hole_y),
    (-hole_x,  hole_y),
    (-hole_x, -hole_y),
    ( hole_x, -hole_y)
]
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints(hole_positions).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")
