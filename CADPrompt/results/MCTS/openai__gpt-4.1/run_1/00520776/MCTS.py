import cadquery as cq

# Parameters
outer_diameter = 1.5
height = 0.381001
hole_diameter = 0.060198

# 1. Sketch the outer circle on the base plane
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# 2. Sketch the inner (hole) circle on the top face and cut through all
cylinder_with_hole = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(hole_diameter / 2)
    .cutThruAll()
)

# Export as STL
cylinder_with_hole.val().exportStl("MCTS.stl")