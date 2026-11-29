import cadquery as cq

# Create a solid cylinder with a radius of 0.75 units and a height of 0.48649 units
result = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Cut a central hole with a diameter of 0.243243243243244 units through the entire height
hole_diameter = 0.243243243243244
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, depth=0.48649)

# Export the result as STL
result.val().exportStl("MCTS.stl")