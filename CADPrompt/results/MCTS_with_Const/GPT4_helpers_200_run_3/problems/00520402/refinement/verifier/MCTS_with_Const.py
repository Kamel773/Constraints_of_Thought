import cadquery as cq

outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654

result = cq.Workplane("XY").circle(outer_dia/2).extrude(height)
result = result.faces("<Z").workplane().circle(inner_dia/2).cutThruAll()

mid_z = height/2
semi_cut_length = outer_dia * 1.1
semi_profile = (
    cq.Workplane("YZ")
    .workplane(offset=mid_z)
    .center(0, 0)
    .moveTo(-semi_cut_dia/2, 0)
    .radiusArc((semi_cut_dia/2, 0), semi_cut_dia/2)
    .lineTo(semi_cut_dia/2, -semi_cut_length)
    .lineTo(-semi_cut_dia/2, -semi_cut_length)
    .close()
)
semi_cylinder = semi_profile.extrude(semi_cut_length, both=True)
result = result.cut(semi_cylinder)

result.val().exportStl("MCTS_with_Const.stl")
