from cadquery import cq

# Define the dimensions
base_length = 0.676776
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704
base_width = 0.20312
extrude_height = 0.75
translate_x = -0.349931

# Create the profile
profile = (cq.Workplane("XY")
           .moveTo(0, 0)
           .lineTo(base_length / 3, peak1)
           .lineTo(2 * base_length / 3, trough1)
           .lineTo(base_length / 2, peak2)
           .lineTo(2 * base_length / 3 + (base_length / 3) / 2, trough2)
           .lineTo(base_length, peak3)
           .lineTo(base_length, 0)
           .lineTo(0, 0)
           .close()
           )

# Extrude the profile to form the 3D object
obj = profile.extrude(extrude_height)

# Translate the object along the x-axis
obj = obj.translate((translate_x, 0, 0))

# Save the object as an STL file
obj.val().exportStl("ToT.stl")