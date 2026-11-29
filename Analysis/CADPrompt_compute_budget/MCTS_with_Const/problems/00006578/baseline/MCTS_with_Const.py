import cadquery as cq
length = 1.5
width = 1.02857
height = 0.17143
hole_d = 0.095635
inset_x = 0.263507
inset_y = 0.219429
wp = cq.Workplane("XY")
result = wp.box(length, width, height)
hole_positions = [
    (-(length/2 - inset_x), -(width/2 - inset_y)),
    ( (length/2 - inset_x), -(width/2 - inset_y)),
    ( (length/2 - inset_x),  (width/2 - inset_y)),
    (-(length/2 - inset_x),  (width/2 - inset_y))
]
result = result.faces("+Z").workplane().pushPoints(hole_positions).hole(hole_d)
result.val().exportStl("MCTS_with_Const.stl")