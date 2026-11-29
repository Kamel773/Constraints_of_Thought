
from cadquery import cq

# Create a small cylinder
thermometer = (
    cq.Workplane("XY")
    .circle(0.075)
    .extrude(0.0375)
)

# Add a long rectangle
thermometer = (
    thermometer
    .faces("<Z")
    .workplane()
    .rect(0.691425, 0.093715)
    .extrude(0.02625)
)

# Rotate the assembly
thermometer = (
    thermometer
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

# Save the output
result = thermometer.val().exportStl("CoT_RS.stl")
   