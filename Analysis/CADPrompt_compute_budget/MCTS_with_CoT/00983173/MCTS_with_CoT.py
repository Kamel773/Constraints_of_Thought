import cadquery as cq

# Parameters
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_offset = 0.125  # distance from center of hole to each edge
cyl_outer_dia = 1.0
cyl_inner_dia = 0.9375
cyl_height = 0.6875
global_z_offset = 0.03125

# Create square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Hole positions (from center)
hole_edge_offset = (square_size / 2) - hole_offset
hole_centers = [
    ( hole_edge_offset,  hole_edge_offset),
    (-hole_edge_offset,  hole_edge_offset),
    (-hole_edge_offset, -hole_edge_offset),
    ( hole_edge_offset, -hole_edge_offset)
]

# Add holes
base = (
    base.faces(">Z")
    .workplane()
    .pushPoints(hole_centers)
    .hole(hole_diameter)
)

# Create hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia / 2)
    .circle(cyl_inner_dia / 2)
    .extrude(cyl_height)
)

# Position cylinder so it passes through base with its bottom flush to base bottom
cylinder = cylinder.translate((0, 0, 0))

# Combine base and cylinder
assembly = base.union(cylinder)

# Apply global Z translation
assembly = assembly.translate((0, 0, global_z_offset))

# Export
assembly.val().exportStl("MCTS_with_CoT.stl")