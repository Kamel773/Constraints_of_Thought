import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter of cylinder
h = 0.09494   # Height of cylinder
d_hole = 0.93038  # Diameter of central hole

# Create the solid cylinder
result = cq.Workplane("XY").circle(d_outer/2).extrude(h)

# Cut the central hole (concentric)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(d_hole)

# Export the result as STL
result.val().exportStl("MCTS.stl")