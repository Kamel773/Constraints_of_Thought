import cadquery as cq

# Cylinder parameters
cyl_height = 1.5
cyl_diameter = 0.6
cyl_radius = cyl_diameter / 2

# Cutout parameters
cut_length = 0.235  # approx 1/4th the diameter
cut_width = cyl_diameter  # equal to cylinder diameter
cut_height = 0.292  # approx 1/5th the height

# Create cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Position the cutout: 
# - The cutout is centered in X (same as cylinder center)
# - The cutout is as wide as the cylinder (covers full Y)
# - The top face of the box is flush with the top of the cylinder, so Z position is (cyl_height - cut_height/2)
# - The box is centered on the cylinder in X, and covers full Y
cutout = (
    cq.Workplane("XY")
    .box(cut_length, cut_width, cut_height)
    .translate((0, 0, cyl_height - cut_height/2))
)

# Cut the rectangular portion from the cylinder
result = result.cut(cutout)

# Export STL
result.val().exportStl("CoT_RS.stl")
