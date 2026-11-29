import cadquery as cq

# Step 1: Define main prism dimensions
length = 1.23418
width = 0.617188
height = 0.75

# Step 2: Define cylinder connector dimensions
cylinder_height = 0.140625
cylinder_diameter = 0.380469
cylinder_radius = cylinder_diameter / 2

# Step 4: Spacing parameters (padding from prism lengthwise edge)
padding = 0.118359

# Step 3 & 5: Compute cylinder center positions
# Both cylinders are centered along the width
center_y = 0  # as the prism's Y=0 is the mid-width
# Along the X (length):
# The lengthwise center of the prism is at X=0.
# So, the left edge is at X = -length/2, right edge is at X = +length/2
# We want the center of cylinder1 at left: x1 = -length/2 + padding + cylinder_radius
# and cylinder2 at right: x2 = +length/2 - padding - cylinder_radius
x1 = -length/2 + padding + cylinder_radius
x2 = +length/2 - padding - cylinder_radius
z_cyl = -height/2 - cylinder_height/2  # place bases flush with bottom of prism

# Step 1: Build the main prism
prism = cq.Workplane('XY').box(length, width, height)

# Step 3: Add the two cylinders at the correct positions
cyl1 = (
    cq.Workplane('XY')
    .center(x1, center_y)
    .workplane(offset=z_cyl + cylinder_height/2)
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)
cyl2 = (
    cq.Workplane('XY')
    .center(x2, center_y)
    .workplane(offset=z_cyl + cylinder_height/2)
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Step 6: Union the bodies
element = prism.union(cyl1).union(cyl2)

# Export the result
element.val().exportStl("Const.stl")