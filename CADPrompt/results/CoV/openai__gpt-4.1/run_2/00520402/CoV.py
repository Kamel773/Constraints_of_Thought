import cadquery as cq

outer_diam = 0.078575
inner_diam = 0.058318
height = 0.75
cut_diam = 0.078654
cut_length = outer_diam + 0.01

# Create main cylinder
result = (
    cq.Workplane('XY')
    .cylinder(height, outer_diam / 2)
    .cut(
        cq.Workplane('XY').cylinder(height, inner_diam / 2)
    )
)

# Create the half-circle cutout
half_circle = (
    cq.Workplane('YZ').center(0, 0)
    .moveTo(0, 0)
    .radiusArc((0, cut_diam / 2), cut_diam / 2)
    .radiusArc((0, -cut_diam / 2), cut_diam / 2)
    .close()
    .extrude(cut_length)
)

# Center the cutout vertically
half_circle = half_circle.translate((0, 0, height / 2))

# Cut the half-circle from the main cylinder
result = result.cut(half_circle)

# Export to STL
result.val().exportStl('CoV.stl')