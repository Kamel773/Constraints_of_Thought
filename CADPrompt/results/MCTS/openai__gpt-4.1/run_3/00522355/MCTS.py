import cadquery as cq

# Parameters
d_outer = 0.533654  # Outer diameter
wall_thickness = 0.017308
height = 0.75
d_inner = d_outer - 2 * wall_thickness
bottom_hole_d = 0.090144
bottom_hole_depth = 0.034616

# 1. Create the hollow cylinder (body)
result = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# 2. Close off the bottom with a disk
# Place at Z = 0 (bottom face)
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(d_outer / 2)
    .extrude(wall_thickness)
)

# 3. Create a small hollow at the center of the bottom face
# Cut a tiny cylinder downward from the inner face of the bottom disk
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(bottom_hole_d / 2)
    .cutBlind(-bottom_hole_depth)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")