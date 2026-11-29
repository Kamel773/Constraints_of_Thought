import cadquery as cq

# Parameters
outer_diameter = 0.078575
inner_diameter = 0.058318
height = 0.75
semi_cut_diameter = 0.078654

# Step 1-3: Create a hollow cylinder (tube), aligned with Z, centered at origin
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2

cylinder = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .circle(inner_radius)
    .extrude(height, both=True)
)

# Step 4: Create a semi-circular profile for the cut
semi_radius = semi_cut_diameter / 2

# Step 5-6: Position the semi-circle at mid-height, perpendicular to Z, with flat edge tangent to inner wall and oriented along X
# The semi-circle's center is at (0,0,0), flat edge along X axis
# To make the flat edge tangent to the inner wall, offset the semi-circle along X by (inner_radius - semi_radius)
flat_edge_x = inner_radius - semi_radius

semi_cut_profile = (
    cq.Workplane("XZ")  # Perpendicular to Z, origin at (0,0,0)
    .center(flat_edge_x, 0)
    .moveTo(0, 0)
    .radiusArc((2*semi_radius, 0), semi_radius)  # bottom flat edge
    .threePointArc((semi_radius, semi_radius), (0, 0))
    .close()
)

# Step 7: Extrude the semi-circle to make a cutting solid
# Extrude in Y direction with a length much larger than the outer diameter to ensure a through cut
extrude_length = outer_diameter * 2
semi_cut = semi_cut_profile.extrude(extrude_length, both=True)

# Cut the semi-circular solid from the cylinder
result = cylinder.cut(semi_cut)

# Export the result as STL
result.val().exportStl("Const.stl")