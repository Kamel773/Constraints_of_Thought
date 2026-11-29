import cadquery as cq
# Create a square with dimensions 1.3125 inches by 1.3125 inches as the base of the object.
base = cq.Workplane("XY").rect(1.3125, 1.3125)
# Extrude the square to a height of 0.0625 inches to create the base solid.
base_extruded = base.extrude(0.0625)
# Create four tiny circular holes, each with a diameter of 0.05 inches, positioning each one near a corner of the square.
hole1 = base_extruded.faces("+Z").fillet(0.05).hole(0.025)
hole2 = base_extruded.faces("+Z").fillet(0.05).hole(0.025)
hole3 = base_extruded.faces("+Z").fillet(0.05).hole(0.025)
hole4 = base_extruded.faces("+Z").fillet(0.05).hole(0.025)
# Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches.
cylinder = cq.Workplane("XY").circle(0.5).extrude(0.6875)
cylinder_hollow = cylinder.faces("+Z").hole(0.46875)
# Position this cylinder so that it intersects the square in the middle and extends through it.
assembly = hole1.union(cylinder_hollow)
# Translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches.
result = assembly.translate((0, 0, 0.03125))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")