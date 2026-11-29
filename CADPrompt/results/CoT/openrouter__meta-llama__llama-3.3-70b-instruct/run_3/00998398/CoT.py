import cadquery as cq

# Define the parameters
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.2888
top_height = 0.204477
bottom_height =0.279461
mid_shift = 0.004644
bottom_shift = 0.2349  # Corrected the value to avoid extremely large shift
extrude_length = 0.75

# Create the irregular pentagon
pentagon = (
    cq.Sketch()
    .vertex((0, top_height))  # Pass coordinates as a tuple
    .lineTo((-mid_length/2 + mid_shift, mid_height))  # Pass coordinates as a tuple and corrected the y-coordinate
    .lineTo((-bottom_length/2 + bottom_shift, -bottom_height))  # Pass coordinates as a tuple
    .lineTo((bottom_length/2 + bottom_shift, -bottom_height))  # Pass coordinates as a tuple
    .lineTo((mid_length/2 + mid_shift, mid_height))  # Pass coordinates as a tuple and corrected the y-coordinate
    .close()
)

# Extrude the pentagon to form the 3D pentagonal prism
prism = pentagon.extrude(extrude_length)

# Save the output
result = prism.val().exportStl('CoT.stl')