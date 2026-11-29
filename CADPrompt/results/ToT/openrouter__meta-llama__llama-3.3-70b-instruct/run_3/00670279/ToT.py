from cadquery import cq

cq = cq
# Define the workplane
workplane = cq.Workplane("XY")
# Create the cylindrical ring
ring = (
    workplane
    .circle(1.5 / 2)
    .extrude(0.26068)
    .faces(">Z")
    .fillet(0.01)
    .hole(1.5 - 0.013033 * 2) # reduced diameter by 0.013033 from both sides
)
# Save the output as an STL file
result = ring.val().exportStl("ToT.stl")