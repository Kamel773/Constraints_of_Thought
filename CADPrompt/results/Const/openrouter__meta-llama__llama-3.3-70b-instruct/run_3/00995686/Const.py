from cadquery import cq

# Step 1: Create a hollow cylinder with specified dimensions
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness

# Create the hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(width)
    .faces("<Z")
    .fillet(wall_thickness)
    .faces(">Z")
    .fillet(wall_thickness)
)

# Step 3: Define the dimensions of the box for cutting
box_height = outer_diameter
box_depth = outer_diameter
box_width = width

# Create the box
box = (
    cq.Workplane("XY")
    .rect(box_width, box_depth)
    .extrude(box_height)
)

# Step 4 & 5: Position the box to intersect with the hollow cylinder and cut out a sector
result = (
    cylinder
    .cut(box)
)

# Export the result as an STL file
result.val().exportStl("Const.stl")