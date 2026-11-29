import cadquery as cq

# Parameters
length = 1.0
width = 0.75
height = 0.75
cyl_diameter = 0.5
cyl_height = height
cyl_outer_radius = cyl_diameter / 2
cyl_inner_radius = cyl_outer_radius - 0.05  # wall thickness of 0.05 units

# Create the rectangular prism
box = cq.Workplane("XY").box(length, width, height)

# Create the hollow cylinder at the center of the box
cyl_outer = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_outer_radius)
    .extrude(cyl_height)
)
cyl_inner = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_inner_radius)
    .extrude(cyl_height)
)
hollow_cylinder = cyl_outer.cut(cyl_inner)

# Combine: cut the hollow cylinder from the box
result = box.cut(hollow_cylinder)

# Export as STL
result.val().exportStl("ToT.stl")