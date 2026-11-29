import cadquery as cq
outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
cut_dia = 0.078654
hollow_cyl = cq.Workplane("XY").circle(outer_dia/2).circle(inner_dia/2).extrude(height)
cut_length = outer_dia * 2
semi_cut = (
    cq.Workplane("YZ")
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((cut_dia/2, 0), cut_dia/2)
    .lineTo(cut_dia/2, -cut_length)
    .lineTo(-cut_dia/2, -cut_length)
    .close()
    .extrude(outer_dia * 2, both=True)
)
semi_cut = semi_cut.rotate((0,0,0), (0,1,0), 90)
semi_cut = semi_cut.translate((0, height/2, 0))
result = hollow_cyl.cut(semi_cut)
result.val().exportStl("MCTS_with_CoT.stl")