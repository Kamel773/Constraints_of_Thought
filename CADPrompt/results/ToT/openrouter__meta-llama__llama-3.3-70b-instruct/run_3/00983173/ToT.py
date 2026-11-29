from cadquery import cq

cq = cq
# Create a square with dimensions 1.3125 inches by 1.3125 inches and extrude it to a height of 0.0625 inches
square = cq.Workplane("XY").rect(1.3125, 1.3125).extrude(0.0625)

# Create four tiny circular holes, each with a diameter of 0.05 inches, positioning each one near a corner of the square
holes = (
    cq.Workplane("XY")
   .pushPoints([(0.1, 0.1), (1.2125, 0.1), (1.2125, 1.2125), (0.1, 1.2125)])
   .circle(0.025)
   .extrude(-0.0625)
)

# Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches
# Position this cylinder so that it intersects the square in the middle and extends through it
cylinder = (
    cq.Workplane("XY")
   .circle(0.5)
   .extrude(0.6875)
    - cq.Workplane("XY")
   .circle(0.46875)
   .extrude(0.6875)
)

# Combine all the shapes into one
result = square.cut(holes).cut(cylinder)

# Translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches
result = result.translate((0, 0, 0.03125))

# Save the output with.val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")