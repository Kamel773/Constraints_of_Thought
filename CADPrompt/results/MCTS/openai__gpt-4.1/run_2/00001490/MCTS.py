import cadquery as cq

# Create a solid cylinder
cylinder = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Cut a central hole through the entire height
hole_diameter = 0.243243243243244
cylinder = cylinder.faces('>Z').workplane(centerOption='CenterOfMass')\
    .hole(hole_diameter, depth=0.48649)

# Export the final model to STL
cylinder.val().exportStl("MCTS.stl")