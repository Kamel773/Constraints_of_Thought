from cadquery import cq

cq = cq

# Create a new assembly
result = (cq.Workplane("XY")
             # Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units
             .rect(0.75, 0.75)
             # Extrude the square along the Z-axis to a height of 0.25 units
             .extrude(0.25)
             # Sketch another square at the top-right corner of the original square with dimensions approximately 0.15 units by 0.15 units
             .workplane(offset=0.25).moveTo(0.75-0.15, 0.75-0.15).rect(0.15, 0.15)
             # Negatively extrude this smaller square by 0.5 units
             .cutBlind(-0.5))

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")