import cadquery as cq

# Step 1: Define main body dimensions
length = 1.23418
width = 0.617188
height = 0.75

# Step 2: Define cylinder dimensions
cylinder_height = 0.140625
cylinder_diameter = 0.380469
cylinder_radius = cylinder_diameter / 2

# Step 5: Padding from each end along the length
end_padding = 0.118359

# Step 4 & 5: Calculate center positions for the two cylinders along the X axis
cylinder_offset_x = (length / 2) - end_padding - cylinder_radius
# Centered along Y, bottom at Z = -height/2
cylinder_center_z = -height / 2
cylinder_center_y = 0

# Step 1: Create the main rectangular prism (centered at origin)
lego_block = cq.Workplane("XY").box(length, width, height)

# Step 3, 4, 5: Create the two cylinders for the bottom tubes
# To extrude along Y, rotate the workplane so Z is aligned with Y
cylinder_1 = (
    cq.Workplane("XY")
    .workplane(offset=cylinder_center_z)
    .center(-cylinder_offset_x, cylinder_center_y)
    .workplane()
    .transformed(rotate=(90,0,0))
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)
cylinder_2 = (
    cq.Workplane("XY")
    .workplane(offset=cylinder_center_z)
    .center(cylinder_offset_x, cylinder_center_y)
    .workplane()
    .transformed(rotate=(90,0,0))
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Step 6: Union the cylinders to the base
lego_with_cylinders = lego_block.union(cylinder_1).union(cylinder_2)

# Export as STL
lego_with_cylinders.val().exportStl("Const.stl")