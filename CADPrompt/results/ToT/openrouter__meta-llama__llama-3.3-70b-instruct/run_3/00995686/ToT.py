from cadquery import cq

cq = cq
# Create a workplane
workplane = cq.Workplane("XY").tag("base")

# Define the dimensions of the hollow cylinder
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness

# Create the hollow cylinder
hollow_cylinder = (
    workplane
    .circle(outer_diameter / 2)
    .extrude(width)
    .faces("<Z").shell(-wall_thickness)
)

# Define the dimensions of the box for cutting
box_height = outer_diameter
box_depth = outer_diameter
box_width = width

# Create the box for cutting
box = (
    workplane
    .rect(box_width, box_depth)
    .extrude(box_height)
)

# Cut out the sector of the hollow cylinder
result = hollow_cylinder.cut(box)

# Export the result as an STL file
result.val().exportStl("ToT.stl")