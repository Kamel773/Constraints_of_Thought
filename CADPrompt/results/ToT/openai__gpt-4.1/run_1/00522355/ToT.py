import cadquery as cq

# Parameters
outer_diameter = 0.533654
wall_thickness = 0.017308
height = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

# Hollow cylinder
cyl = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Close the bottom with a disk
base = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(wall_thickness)
)

# Fuse base to cylinder
result = cyl.union(base)

# Cut the tiny hollow circle at the bottom center
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(bottom_hole_diameter, bottom_hole_depth)
)

# Export STL
result.val().exportStl("ToT.stl")