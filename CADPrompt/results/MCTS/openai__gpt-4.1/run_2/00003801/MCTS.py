import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
h = 0.09494   # Cylinder height
d_hole = 0.93038  # Central hole diameter

# Create the main cylinder
result = cq.Workplane("XY").circle(d_outer / 2).extrude(h)

# Cut the central hole
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(d_hole, h)

# Export to STL
result.val().exportStl("MCTS.stl")