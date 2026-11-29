from cadquery import cq

# Define the dimensions of the base plate
total_length = 0.676776
width = 0.20312

# Calculate the base lengths of the three triangles
# Since the problem doesn't specify the exact distribution of the base lengths,
# we'll assume they are equal for simplicity.
base_length_1 = total_length / 3
base_length_2 = total_length / 3
base_length_3 = total_length - base_length_1 - base_length_2

# Determine the height of each triangle peak and trough
peak_1= 0.102138
trough_1 = 0.059507
peak_2= 0.135891
trough_2 = 0.05773
peak_3=0.089704

# Create the profile of the three connected triangles
profile = (
    cq.Sketch()
    .segment((0,0))
    .lineTo(base_length_1,0)
    .lineTo(base_length_1 / 2, peak_1)
    .lineTo(base_length_1,0)
    .lineTo(base_length_1 + (base_length_2 / 2), trough_1)
    .lineTo(base_length_1 + base_length_2 / 2, peak_2)
    .lineTo(base_length_1 + base_length_2, trough_2)
    .lineTo(base_length_1 + base_length_2 + base_length_3 / 2, peak_3)
    .lineTo(total_length,0)
    .lineTo(0, 0)
    # Removed .close() to avoid attempting to close the sketch with no free edges available
)

# Extrude the profile to form the 3D object
extrusion_height = 0.75
result = cq.Workplane('XY').placeSketch(profile).extrude(extrusion_height)

# Translate the object along the x-axis
translation_x = -0.349931
result = result.translate((translation_x, 0, 0))

# Save the result as an STL file
result.val().exportStl('Const.stl')