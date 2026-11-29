from cadquery import cq

# Create a square base with dimensions 1.3125 inches by 1.3125 inches
square = cq.Workplane("XY").rect(1.3125, 1.3125)

# Extrude the square base to a height of 0.0625 inches
square_extruded = square.extrude(0.0625)

# Create four tiny circular holes, each with a diameter of 0.05 inches
holes = (
    square_extruded
    .faces("<Z").workplane()
    .pushPoints([(0.0625, 0.0625), (0.0625, -0.0625), (-0.0625, 0.0625), (-0.0625, -0.0625)])
    .hole(0.025, 0.0625)
)

# Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches
cylinder = (
    cq.Workplane("XY")
    .circle(0.5).extrude(0.6875)
    .faces("<Z").workplane()
    .circle(0.46875).cutThruAll()
)

# Position the cylinder so that it intersects the square in the middle and extends through it
assembly = (
    holes
    .union(cylinder.translate((0, 0, -0.3125)))
    .translate((0, 0, 0.03125))
)

# Export the assembly as an STL file
assembly.val().exportStl("MCTS.stl")