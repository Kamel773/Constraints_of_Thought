from cadquery import cq

# Define the dimensions
base_length = 0.676776
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704
base_width = 0.20312
extrude_length = 0.75
translate_x = -0.349931

# Create the profile
profile = (cq.Sketch()
            .segment((0, 0), (base_length / 3, peak1))
            .segment((base_length / 3, peak1), (base_length / 2, trough1))
            .segment((base_length / 2, trough1), (base_length / 2, peak2))
            .segment((base_length / 2, peak2), (base_length * 2 / 3, trough2))
            .segment((base_length * 2 / 3, trough2), (base_length, peak3))
            .segment((base_length, peak3), (base_length, 0))
            .segment((base_length, 0), (0, 0))
           )

# Extrude the profile to form the 3D object
result = (cq.Workplane('XY')
          .placeSketch(profile)
          .extrude(extrude_length)
          .translate((translate_x, 0, 0))
         )

# Save the result to an STL file
result.val().exportStl('CoT.stl')