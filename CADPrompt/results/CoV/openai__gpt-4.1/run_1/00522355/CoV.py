import cadquery as cq

# Parameters
global outer_dia, wall_thickness, height, inner_dia, bottom_hole_dia, bottom_hole_depth
outer_dia = 0.533654
wall_thickness = 0.017308
height = 0.75
inner_dia = outer_dia - 2 * wall_thickness
bottom_hole_dia = 0.090144
bottom_hole_depth = 0.034616

# Create hollow cylinder (tube)
result = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(height)
)

# Add bottom disk (bottom cover)
bottom_disk = (
    cq.Workplane('XY')
    .circle(inner_dia/2)
    .extrude(1e-3)  # Extrude a tiny but nonzero thickness, e.g., 1 micrometer
)

result = result.union(bottom_disk)

# Add hole in the bottom (through bottom face)
result = result.faces('>Z').workplane(centerOption="CenterOfMass").hole(bottom_hole_dia, depth=bottom_hole_depth)

# Export to STL
result.val().exportStl('CoV.stl')