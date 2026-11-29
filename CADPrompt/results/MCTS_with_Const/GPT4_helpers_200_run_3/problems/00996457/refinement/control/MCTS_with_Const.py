import cadquery as cq
large_radius = 0.489821
small_radius = 0.319623
offset_x = 0.260308
height = 0.006808
center1 = (-(offset_x/2), 0)
center2 = ((offset_x/2), 0)
base = (
    cq.Workplane('XY')
    .moveTo(center1[0], center1[1]).circle(large_radius)
    .moveTo(center2[0], center2[1]).circle(large_radius)
    .consolidateWires()
    .faces().first()
    .extrude(height)
)
cutout = (
    cq.Workplane('XY')
    .moveTo(center1[0], center1[1]).circle(small_radius)
    .moveTo(center2[0], center2[1]).circle(small_radius)
    .consolidateWires()
    .faces().first()
    .extrude(height + 1e-4)
)
result = base.cut(cutout)
result.val().exportStl("MCTS_with_Const.stl")