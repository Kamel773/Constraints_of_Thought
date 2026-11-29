import cadquery as cq
# This script creates a rectangular prism and cuts a semi-circular slot centered on one long face as requested.
length = 1.5
width = 0.52105
height = 0.15789
semicircle_diameter = 1.701232

# Create the base rectangular prism
prism = cq.Workplane("XY").box(length, width, height)

# The semi-circle cutout should be centered on one of the long faces (length x height face), extruded through the height.
# We'll use the Y-min face (at Y = -width/2)
# The semi-circle profile will be on a workplane located at Y = -width/2, centered in X and Z

# Workplane positioned on the center of the Y-min face
semi_circle_profile = (
    cq.Workplane("XZ")
    .workplane(offset=-width/2)
    .center(0, 0)
    # Draw semi-circle: start at ( -r, 0 ), arc to ( r, 0 ), then line back
    .moveTo(-semicircle_diameter/2, 0)
    .threePointArc((0, semicircle_diameter/2), (semicircle_diameter/2, 0))
    .lineTo(-semicircle_diameter/2, 0)
    .close()
)

# Extrude this profile through the full height of the prism, centered at Z=0
# The height direction is normal to XZ, i.e. along Y, but since the workplane is already placed at Y=-width/2,
# we need to extrude into the part (positive Y). We'll extrude enough to fully cut through the prism.
# The cut only needs to go through the height (Z-direction), so we make the profile as wide as needed
# but the extrusion distance is width + a bit extra to ensure complete cut
extrude_depth = width + 0.2  # go well past the back face

cutout = semi_circle_profile.extrude(extrude_depth, both=False)

# Cut the semi-circular slot from the prism
result = prism.cut(cutout)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
