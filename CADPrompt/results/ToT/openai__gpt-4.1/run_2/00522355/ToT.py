import cadquery as cq

# Parameters
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

# Derived parameters
inner_diameter = outer_diameter - 2 * wall_thickness

# Create hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Close the bottom with a solid disk
result = (
    result.union(
        cq.Workplane("XY")
        .circle(outer_diameter / 2)
        .circle(inner_diameter / 2)
        .extrude(wall_thickness)
    )
)

# Cut a small hole in the center of the bottom
result = (
    result.cut(
        cq.Workplane("XY")
        .center(0, 0)
        .circle(bottom_hole_diameter / 2)
        .extrude(bottom_hole_depth)
    )
)

# Export as STL
result.val().exportStl("ToT.stl")