import cadquery as cq

# Parameters
cylinder_height = 0.09494
outer_diameter = 1.5
hole_diameter = 0.93038

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(cylinder_height)
)

# Cut the central through-hole
result = (
    result
    .faces("<Z")  # select the bottom face
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, depth=cylinder_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")