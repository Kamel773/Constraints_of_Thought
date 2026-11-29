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

# Calculate the length of the base for each triangle
base1 = (base_length / 2) * (peak1 / (peak1 + peak2))
base2 = base_length - base1 - ((base_length / 2) * (peak3 / (peak2 + peak3)))
base3 = base_length - base1 - base2

# Create the 3D model
result = (cq.Workplane('XY').moveTo(0, -base_width/2).lineTo(base1, -base_width/2).lineTo(base1, peak1).lineTo(base1+base2, trough1).lineTo(base1+base2, peak2).lineTo(base1+base2+base3, trough2).lineTo(base1+base2+base3, peak3).lineTo(base_length, -base_width/2).lineTo(0, -base_width/2).close().extrude(extrude_height).translate((translate_x, 0, 0)))

# Save the model to an STL file
result.val().exportStl('CoT_RS.stl')