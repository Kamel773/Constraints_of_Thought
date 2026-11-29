import cadquery as cq
# Create a square with dimensions 1.3125 inches by 1.3125 inches as the base shape.
base = cq.Workplane('XY').rect(1.3125, 1.3125)
# Extrude the square to a height of 0.0625 inches to create the base solid.
base = base.extrude(0.0625)
# Create four tiny circular holes, each with a diameter of 0.05 inches, positioning each one near a corner of the square.
hole1 = cq.Workplane('XY').moveTo(0.0625, 0.0625).circle(0.025).extrude(-0.0625)
hole2 = cq.Workplane('XY').moveTo(1.3125 - 0.0625, 0.0625).circle(0.025).extrude(-0.0625)
hole3 = cq.Workplane('XY').moveTo(0.0625, 1.3125 - 0.0625).circle(0.025).extrude(-0.0625)
hole4 = cq.Workplane('XY').moveTo(1.3125 - 0.0625, 1.3125 - 0.0625).circle(0.025).extrude(-0.0625)
# Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches.
cylinder = cq.Workplane('XY').circle(0.5).extrude(0.6875) - cq.Workplane('XY').circle(0.46875).extrude(0.6875)
# Position this cylinder so that it intersects the square in the middle and extends through it.
cylinder = cylinder.translate((0, 0, -0.0625 + 0.6875 / 2))
# Combine all the parts into a single assembly and translate it slightly in the Z-axis by approximately 0.03125 inches.
result = (base - hole1 - hole2 - hole3 - hole4) + cylinder
result = result.translate((0, 0, 0.03125))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")