from cadquery import cq

# Define the dimensions
base_length = 0.676776
peak1= 0.102138
trough1 = 0.059507
peak2= 0.135891
trough2 = 0.05773
peak3 = 0.089704
base_width = 0.20312
extrude_height = 0.75
translate_x = -0.349931

# Create the profile
profile = (cq.Sketch()
         .segment((0, 0), (base_length / 3, 0))
         .segment((base_length / 3, 0), (base_length / 3, peak1))
         .segment((base_length /3, peak1), (2 * base_length / 3, trough1))
         .segment((2 * base_length / 3, trough1), (2 * base_length / 3, peak2))
         .segment((2 * base_length / 3, peak2), (base_length - base_length / 3, trough2))
         .segment((base_length - base_length / 3, trough2), (base_length - base_length / 3, peak3))
         .segment((base_length - base_length / 3, peak3), (base_length, 0))
         .close()
           )

# Extrude the profile to create the 3D object
obj = (cq.Workplane("XY")
     .add(profile)
     .extrude(extrude_height)
       )

# Translate the object
obj = obj.translate((translate_x, 0, 0))

# Save the object as an STL file
obj.val().exportStl("CoT.stl")