import cadquery as cq

length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

main = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))

# Generate all the cutout solids directly, not as Workplanes
cutout_solids = [
    cq.Workplane('XY')
        .center(xo, yo)
        .rect(cutout_size, cutout_size)
        .extrude(height)
        .val()
    for xo in [length / 2 - cutout_size / 2, -(length / 2 - cutout_size / 2)]
    for yo in [width / 2 - cutout_size / 2, -(width / 2 - cutout_size / 2)]
]

# Combine all cutout solids into one compound
cutouts = cq.Compound.makeCompound(cutout_solids)

result = main.cut(cutouts)
result.val().exportStl('CTP.stl')