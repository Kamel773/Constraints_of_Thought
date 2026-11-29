import cadquery as cq

# Define dimensions
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness

# Create hollow cylinder (the pipe)
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(width)
)

# Create box for cutting
# The box will be positioned to remove a sector from the cylinder
# Size: length = outer_diameter (covers full diameter),
#       height = outer_diameter (covers full diameter vertically),
#       width = width (matches pipe width)
box = (
    cq.Workplane("XY")
    .box(outer_diameter, outer_diameter, width, centered=(False, True, False))
    .translate((outer_diameter / 2, 0, width / 2))
)

# Cut the box from the pipe to remove a sector
result = pipe.cut(box)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")