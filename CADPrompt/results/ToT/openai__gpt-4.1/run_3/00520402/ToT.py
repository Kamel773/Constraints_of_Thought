import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
semi_cut_diameter = 0.078654

# Create hollow cylinder
tube = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Create the semi-circular cutout shape (extruded semicircle)
# The cut will be from the middle of the cylinder
# First, create a 2D semicircle on YZ plane, then extrude in X direction
semi_circle = (
    cq.Workplane("YZ")
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((semi_cut_diameter / 2, 0), semi_cut_diameter / 2)
    .lineTo(0, 0) # close the semicircle
    .close()
    .extrude(outer_diameter) # thickness covers the whole diameter of tube
)

# Position the semicircle cutout at the middle of the cylinder (along Z at height/2)
# The cutout needs to be centered, so translate by (height/2) in Z and by (-outer_diameter/2) in X
semi_circle_cut = semi_circle.translate((0, 0, height / 2)).translate((-outer_diameter/2, 0, 0))

# Cut the semicircle out from the tube
result = tube.cut(semi_circle_cut)

# Export as STL
result.val().exportStl("ToT.stl")