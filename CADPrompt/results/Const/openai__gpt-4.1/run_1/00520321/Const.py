import cadquery as cq

# Step 1: Create the main body (rectangular prism)
length = 1.23418
width = 0.617188
height = 0.75

prism = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Step 2: Define cylinder dimensions
cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2
cyl_height = 0.140625

# Step 3: Compute cylinder positions
# Center along width (Y), bottom face in Z
center_y = 0
center_z = -height / 2 - cyl_height / 2

# Step 4: Compute X positions with padding from the length edges
edge_padding = 0.118359
half_length = length / 2
# Cylinder centers are measured from box center along X
cylinder_centers_x = [
    -half_length + edge_padding + cyl_radius,
    +half_length - edge_padding - cyl_radius
]

# Step 5: Create and position the two cylinders
lego = prism
for x in cylinder_centers_x:
    cylinder = (
        cq.Workplane("XY")
        .center(x, center_y)
        .workplane(offset=center_z)
        .circle(cyl_radius)
        .extrude(cyl_height)
    )
    lego = lego.union(cylinder)

# Export the final solid
lego.val().exportStl("Const.stl")