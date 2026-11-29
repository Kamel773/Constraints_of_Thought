import cadquery as cq

# Parameters
outer_diameter = 1.5
inner_diameter = 0.93038
height = 0.09494

# Create the outer cylinder
cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Cut the central hole
result = cylinder.faces('>Z').workplane().hole(inner_diameter, height)

# Export as STL
result.val().exportStl("ToT.stl")