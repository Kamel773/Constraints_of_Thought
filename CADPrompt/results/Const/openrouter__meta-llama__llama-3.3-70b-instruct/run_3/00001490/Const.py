from cadquery import cq

cq.Workplane("XY")  # Start with a clean Workplane

# Define the cylinder's dimensions
height = 0.48649
radius = 0.75

cylinder = (cq.Workplane("XY")
            .circle(radius)
            .extrude(height))

# Define the central circular cutout's dimensions
cutout_diameter = 0.243243243243244
cutout_radius = cutout_diameter / 2

cutout = (cq.Workplane("XY")
          .circle(cutout_radius)
          .extrude(height))

# Perform a subtractive Boolean operation to remove the cutout from the cylinder
result = cylinder - cutout

# Export the result as an STL file
result.val().exportStl("Const.stl")