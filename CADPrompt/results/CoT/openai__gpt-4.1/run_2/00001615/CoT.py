import cadquery as cq

# Cylinder parameters
cyl_height = 1.5
cyl_diameter = 0.6
cyl_radius = cyl_diameter / 2

# Cutout parameters
cut_length = 0.235   # along X
cut_width = cyl_diameter  # along Y
cut_height = 0.292   # along Z

# Create the main cylinder
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Position the cutout: center it along Y, start at the top center (X=0, Y=0, Z=cyl_height),
# and extend downward along -Z
cutout = (
    cq.Workplane("XY")
    .rect(cut_length, cut_width)
    .extrude(cut_height)
    .translate((cut_length/2, 0, cyl_height - cut_height/2))
)

# Subtract the cutout from the cylinder
result = cylinder.cut(cutout)

# Export to STL
result.val().exportStl("CoT.stl")
