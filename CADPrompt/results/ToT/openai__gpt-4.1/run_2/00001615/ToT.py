import cadquery as cq

# Cylinder parameters
cyl_height = 1.5
cyl_diameter = 0.6
cyl_radius = cyl_diameter / 2

# Cutout parameters
cut_length = 0.235  # Along X
cut_width = cyl_diameter  # Along Y
cut_height = 0.292  # Along Z

# Create the base cylinder
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Create the cutting box
cut_box = (
    cq.Workplane("XY")
    .box(cut_length, cut_width, cut_height, centered=(True, True, False))
    .translate((0, 0, cyl_height - cut_height))
)

# Cut the box from the cylinder
result = cylinder.cut(cut_box)

# Export to STL
result.val().exportStl("ToT.stl")