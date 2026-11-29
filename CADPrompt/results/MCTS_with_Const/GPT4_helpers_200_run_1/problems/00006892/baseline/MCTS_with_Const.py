import cadquery as cq

length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

result = cq.Workplane('XY').box(length, width, height)

cut = (
    cq.Workplane('XY')
    .workplane(offset=width/2)
    .center(0, 0)
    .moveTo(-semi_radius, 0)
    .lineTo(semi_radius, 0)
    .threePointArc((0, semi_radius), (-semi_radius, 0))
    .close()
    .extrude(-height)
)

result = result.cut(cut)

result.val().exportStl("MCTS_with_Const.stl")