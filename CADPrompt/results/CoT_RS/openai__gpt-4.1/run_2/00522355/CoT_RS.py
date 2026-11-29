import cadquery as cq

# Dimensions
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

# 1. Create hollow cylinder (tube)
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# 2. Close off the bottom with a disk
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(inner_diameter / 2)
    .extrude(-wall_thickness)
)

# 3. Create a small hollow circle (hole) at the center of the bottom disk
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(bottom_hole_diameter, depth=bottom_hole_depth)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
