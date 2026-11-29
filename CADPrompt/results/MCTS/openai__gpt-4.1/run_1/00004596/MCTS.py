import cadquery as cq

# Parameters
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5

# Step 1 & 2: Create the outer cylinder horizontally (extrude along X)
# CadQuery's extrude() extrudes along the workplane's Z by default, and does not support a 'dir' kwarg.
# To make a 'horizontal' cylinder along X, we build it along Z and then rotate it.
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(length)
    .rotate((0,0,0), (0,1,0), 90)  # Rotate from Z to X axis
)

# Step 3 & 4: Cut the inner hole (hollow section) along the X axis
result = (
    result.faces("<X")
    .workplane(centerOption="CenterOfMass")
    .circle(inner_diameter / 2)
    .extrude(length, combine="cut")  # No 'dir' kwarg
)

# Export to STL
result.val().exportStl("MCTS.stl")