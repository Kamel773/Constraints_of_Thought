import cadquery as cq

# 1. Sketch a circle with a diameter of 0.75 units on the XY plane.
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5

# Create outer cylinder, oriented along X (Rotate after extrusion)
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(length)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

# Cut the inner concentric hole
hollow_cylinder = (
    cylinder.faces("<X")
    .workplane(centerOption="CenterOfMass")
    .circle(inner_diameter / 2)
    .cutThruAll()
)

# Export to STL
hollow_cylinder.val().exportStl("MCTS.stl")