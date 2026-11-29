import cadquery as cq

# Parameters
d_outer = 1.5         # Outer diameter
h = 0.09494           # Height
d_hole = 0.93038      # Hole diameter

# Create main cylinder
result = cq.Workplane("XY").circle(d_outer/2).extrude(h)

# Cut central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(d_hole, h)

# Export as STL
result.val().exportStl("CoT.stl")