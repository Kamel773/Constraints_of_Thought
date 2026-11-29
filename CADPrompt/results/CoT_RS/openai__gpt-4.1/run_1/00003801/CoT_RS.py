import cadquery as cq

# Define parameters
outer_diameter = 1.5
height = 0.09494
hole_diameter = 0.93038

# Create the outer cylinder
cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Cut the central hole
result = cylinder.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, height)

# Export as STL
result.val().exportStl("CoT_RS.stl")