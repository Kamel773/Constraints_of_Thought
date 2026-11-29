import cadquery as cq
rect_length = 0.75
rect_width = 0.75
semi_dia = 0.75
semi_rad = semi_dia / 2
thickness = 0.16071
cutout_dia = semi_dia / 4
cutout_rad = cutout_dia / 2
profile = (
    cq.Workplane("XY")
    .moveTo(-rect_width/2, semi_rad)
    .lineTo(rect_width/2, semi_rad)
    .lineTo(rect_width/2, rect_length + semi_rad)
    .lineTo(-rect_width/2, rect_length + semi_rad)
    .close()
    .moveTo(0, 0)
    .radiusArc((semi_rad, semi_rad), -semi_rad)
    .radiusArc((0, semi_rad), -semi_rad)
)
solid = profile.extrude(thickness)
cutout_center_y = semi_rad
result = solid.faces("<Z").workplane(origin=(0, cutout_center_y, 0)).hole(cutout_dia, depth=thickness)
result.val().exportStl("MCTS_with_Const.stl")
