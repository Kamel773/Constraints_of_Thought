import cadquery as cq
# Create a square with dimensions 1.3125 inches by 1.3125 inches as the base of the object.
base = cq.Workplane("XY").rect(1.3125, 1.3125)
# Extrude the square to a height of 0.0625 inches to create the base solid.
base = base.extrude(0.0625)
# Create four tiny circular holes, each with a diameter of 0.05 inches, near the corners of the square base.
holes = [
    cq.Workplane("XY").moveTo(0.1, 0.1).circle(0.025).extrude(-0.0625).val(),
    cq.Workplane("XY").moveTo(1.2125, 0.1).circle(0.025).extrude(-0.0625).val(),
    cq.Workplane("XY").moveTo(1.2125, 1.2125).circle(0.025).extrude(-0.0625).val(),
    cq.Workplane("XY").moveTo(0.1, 1.2125).circle(0.025).extrude(-0.0625).val()
]
# Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches.
cylinder = cq.Workplane("XY").circle(0.5).extrude(0.6875) - cq.Workplane("XY").circle(0.46875).extrude(0.6875)
# Position this cylinder so that it intersects the square in the middle and extends through it.
cylinder = cylinder.translate((0, 0, -0.3125))
# Combine the base solid and the holes, then subtract the holes from the base solid.
result = base - cq.Compound.makeCompound(holes)
# Combine the result with the cylinder.
result = result.union(cylinder)
# Translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches.
result = result.translate((0, 0, 0.03125))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")