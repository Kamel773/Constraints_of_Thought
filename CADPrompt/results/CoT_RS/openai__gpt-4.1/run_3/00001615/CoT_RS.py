import cadquery as cq

# Cylinder parameters
cyl_height = 1.5
cyl_diameter = 0.6
cyl_radius = cyl_diameter / 2

# Cutout parameters
cutout_length = 0.235  # along X
cutout_width = cyl_diameter  # along Y
cutout_height = 0.292  # along Z

# Create the base cylinder
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# The cutout box will be positioned so that its top face is flush with the top of the cylinder.
# Its center in Z will be at: (cyl_height) - (cutout_height / 2)
# In X and Y, it is centered, so X=0, Y=0.

cutout = (cq.Workplane("XY")
            .box(cutout_length, cutout_width, cutout_height, centered=(True, True, False))
            .translate((0, 0, cyl_height - cutout_height)))

# Subtract the cutout from the cylinder
result = cylinder.cut(cutout)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")