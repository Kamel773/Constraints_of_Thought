import cadquery as cq

# Parameters
length = 0.668421
width = 0.334211
height = 0.668421
dia = 0.2625

# Create base rectangle (on XY plane, lower-left at (0,0))
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Position of the top-right corner (on XY plane, z=0)
x_corner = length / 2
y_corner = width / 2

# Cut the circular quadrant at the top-right corner
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(x_corner, y_corner)
    .hole(dia)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")