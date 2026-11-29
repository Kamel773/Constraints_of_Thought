import cadquery as cq

length = 1.5
width = 0.52105
height = 0.15789
semi_diam = 1.701232
semi_radius = semi_diam / 2

# Create the base box
result = cq.Workplane('XY').box(length, width, height)

# Create the semi-circular cutout as a face, then extrude
semi_profile = (
    cq.Workplane('XZ')
    .center(0, 0)
    .moveTo(-semi_radius, 0)
    .threePointArc((0, semi_radius), (semi_radius, 0))
    .lineTo(-semi_radius, 0)
    .close()
)

semi_cut = semi_profile.extrude(width, both=True).translate((0, width/2, 0))

# Cut the semi-circular shape from the box
result = result.cut(semi_cut)

# Export to STL
result.val().exportStl('CoV.stl')