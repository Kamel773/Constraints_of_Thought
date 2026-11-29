from cadquery import cq

cq = cq
# Create a workplane at Z=0
workplane = cq.Workplane("XY")
# Create a hollow cylinder with the specified dimensions
cylinder = (
    workplane
    .circle(0.03906).extrude(0.75)  # Outer diameter: 0.07812 units, so radius is 0.03906 units
    .faces(">Z")  # Select the top face of the cylinder
    .circle(0.02337).extrude(-0.75)  # Inner diameter: 0.046741 units, so radius is 0.02337 units
)
# Center the cylinder vertically by translating it along the Z-axis by half its height
centered_cylinder = cylinder.translate((0, 0, -0.375))
# Save the result as an STL file
centered_cylinder.val().exportStl("ToT.stl")