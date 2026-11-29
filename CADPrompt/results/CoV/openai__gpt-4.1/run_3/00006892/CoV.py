import cadquery as cq

length = 1.5
width = 0.52105
height = 0.15789
semicircle_diam = 0.75 + 2 * 0.067116
semicircle_rad = semicircle_diam / 2

# The 'center' parameter is not valid for box(); instead, box() is always centered in CadQuery 2.x
base = cq.Workplane('XY').box(length, width, height)

semicircle_cut = (
    cq.Workplane('XZ')
    .center(0, -width / 2)
    .moveTo(-semicircle_rad, 0)
    .threePointArc((0, semicircle_rad), (semicircle_rad, 0))
    .lineTo(semicircle_rad, -height / 2)
    .lineTo(-semicircle_rad, -height / 2)
    .close()
    .extrude(width, both=False)
)

result = base.cut(semicircle_cut)
result.val().exportStl('CoV.stl')