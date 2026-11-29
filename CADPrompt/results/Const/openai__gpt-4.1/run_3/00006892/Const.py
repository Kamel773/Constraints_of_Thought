import cadquery as cq

# Step 1: Define dimensions for the rectangular prism
length = 1.5
width = 0.52105
height = 0.15789

# Step 2: Compute the semi-circle diameter
semi_circle_diameter = (length / 2) + (2 * 0.067116)  # ≈ 1.701232
semi_circle_radius = semi_circle_diameter / 2

# Step 3: Create the rectangular prism
prism = cq.Workplane("XY").box(length, width, height)

# Step 4: Create the semi-circular profile
# We will draw the semi-circle so its flat side is flush with and centered on one of the long (length x width) faces
# Let's pick the bottom face at z = -height/2
# Create the semi-circle profile on that face, centered on the length, centered on the width
semi_circle_center_x = 0  # Centered along length
semi_circle_center_y = 0  # Centered along width
semi_circle_center_z = -height/2  # At the bottom face

# The flat edge should be flush with the face, so the semi-circle's center should be offset so that the flat edge is aligned with the prism's side
# Since the face is at z = -height/2, and we will extrude in +Z, we can draw on the XY plane at z = -height/2
# We'll make the semi-circle such that its flat edge is colinear with the negative X face (that is, the long face at x = -length/2), but to match the intent, we want the semi-circle to cut inwards from the long face (on length x width face)
# We'll draw the semi-circle on the negative X face (at x = -length/2), centered in Y and Z, and extrude through the prism in the +X direction.

# So, create a workplane on the -X face ("YZ" plane at x = -length/2)
semi_circle_profile = (
    cq.Workplane("YZ")
    .transformed(offset=( -length/2, 0, 0 ))
    .center(0, 0)
    .moveTo(0, -semi_circle_radius)
    .radiusArc((0, semi_circle_radius), semi_circle_radius)
    .close()
)

# Step 5: Extrude the semi-circle through the prism (along X, the full length)
semi_circle_cut = semi_circle_profile.extrude(length)

# Step 6: Subtract the extruded semi-circle from the prism
final = prism.cut(semi_circle_cut)

# Export the final object
final.val().exportStl("Const.stl")