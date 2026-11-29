import cadquery as cq
height = 0.75
outer_diam = 0.078575
inner_diam = 0.058318
cut_diam = 0.078654
outer_cyl = cq.Workplane("XY").circle(outer_diam/2).extrude(height)
inner_cyl = cq.Workplane("XY").circle(inner_diam/2).extrude(height)
hollow_cyl = outer_cyl.cut(inner_cyl)
# Build a REVOLVE PROFILE (must be a single closed wire!)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(cut_diam/2, 0)
    .threePointArc((cut_diam/2, height/2), (0, height/2))
    .lineTo(0, 0)
    .close()
)
semi_cyl = profile.revolve(angleDegrees=180)
# Move the cut into correct position
semi_cyl_cut = semi_cyl.translate((0, 0, height/2))
result = hollow_cyl.cut(semi_cyl_cut)
result.val().exportStl("MCTS_with_Const.stl")