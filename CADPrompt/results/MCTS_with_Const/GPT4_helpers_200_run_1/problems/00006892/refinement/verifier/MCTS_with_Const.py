import cadquery as cq

length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

result = cq.Workplane('XY').box(length, width, height)

semi_circle = (
    cq.Workplane('YZ')
    .center(0, width / 2)
    .moveTo(-semi_radius, 0)
    .lineTo(semi_radius, 0)
    .radiusArc((0, semi_radius), semi_radius)
    .close()
)

cut = semi_circle.extrude(height, both=True)

result = result.cut(cut)

result.val().exportStl("MCTS_with_Const.stl")