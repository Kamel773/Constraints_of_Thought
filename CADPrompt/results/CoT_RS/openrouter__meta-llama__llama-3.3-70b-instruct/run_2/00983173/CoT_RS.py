from cadquery import cq

# Create a square with dimensions 1.3125 inches by1.3125 inches and extrude it to a height of0.0625 inches
square = cq.Workplane("XY").rect(1.3125, 1.3125).extrude(0.0625)

# Create four tiny circular holes, each with a diameter of 0.05 inches, positioning each one near a corner of the square
holes = (
    cq.Workplane("XY").move(0.0625, 0.0625).circle(0.025).extrude(-0625) +
    cq.Workplane("XY").move(1.25, 0.0625).circle(0.025).extrude(-0625) +
    cq.Workplane("XY").move(0.0625, 1.25).circle(0.025).extrude(-0625) +
    cq.Workplane("XY").move(1.25, 1.25).circle(0.025).extrude(-0.0625)
)

# Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of0.6875 inches
inner_cylinder = cq.Workplane("XY").circle(0.46875).extrude(0.6875)
outer_cylinder = cq.Workplane("XY").circle(0.5).extrude(0.6875)
hollow_cylinder = outer_cylinder - inner_cylinder

# Position the cylinder so that it intersects the square in the middle and extends through it
assembly = square - holes + hollow_cylinder

# Translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches
result = assembly.translate((0, 0, 0.03125))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")