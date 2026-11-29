from cadquery import cq

cq = cq
# Create a workplane
workplane = cq.Workplane("XY")

# Create a hollow cylinder
cylinder = (
    workplane
    .circle(0.0392875).extrude(0.75)  # Outer circle
    .faces("<Z").shell(-0.029159)  # Inner circle
)

# Cut a semi-circular shape
result = (
    cylinder
    .faces(">Z[0]")  # Select the middle face
    .rect(0.039327, 0.039327, centered=True)  # Create a rectangle for the cut
    .cut(
        workplane
        .moveTo(-0.039327 / 2, -0.039327 / 2)
        .circle(0.039327).extrude(0.75)  # Semi-circular cut
        .rotate((0, 0, 0), (0, 0, 1), 90)  # Rotate the cut
        .translate((0, 0, 0.75 / 2))  # Move the cut to the middle
    )
)

# Export the result to an STL file
result.val().exportStl("ToT.stl")