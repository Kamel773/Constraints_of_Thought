import cadquery as cq

outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654

# Main cylinder with central hole
result = (
    cq.Workplane('XY')
    .circle(outer_dia / 2)
    .extrude(height)
    .faces('>Z')
    .workplane()
    .hole(inner_dia)
)

# Semi-circular cutter on the side
cutter = (
    cq.Workplane('XZ')
    .center(0, height / 2)
    .moveTo(0, 0)
    .radiusArc((semi_cut_dia / 2, 0), semi_cut_dia / 2)
    .radiusArc((0, 0), -semi_cut_dia / 2)
    .close()
    .extrude(outer_dia * 1.5, both=True)
)

# Cut the semi-circle from the main body
result = result.cut(cutter)

# Export to STL
result.val().exportStl('CoV.stl')