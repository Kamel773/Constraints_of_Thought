import cadquery as cq

# Cylinder dimensions
cyl_height = 0.375
cyl_diameter = 1.5
hole_diameter = 0.237219

# Create the main cylinder
result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Cut the central through hole (start at bottom face, cut through entire height)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, cyl_height)

# Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")
