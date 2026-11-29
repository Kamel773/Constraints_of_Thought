import cadquery as cq

# Parameters
outer_diameter = 0.533654
wall_thickness = 0.017308
height = 0.75
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

inner_diameter = outer_diameter - 2 * wall_thickness

# Create the hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Close off the bottom with a disk
result = (
    result
    .faces("<Z")
    .workplane()
    .circle(inner_diameter / 2)
    .circle(0)
    .extrude(-wall_thickness)
)

# Create a tiny hollow circle (hole) in the center of the bottom
result = (
    result
    .faces("<Z")
    .workplane()
    .hole(bottom_hole_diameter, bottom_hole_depth)
)

# Export as STL
result.val().exportStl("ToT.stl")