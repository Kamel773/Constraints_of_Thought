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

# Step 1: Sketch the 2D profile of the three connected triangles
profile = (cq.Sketch()
           .segment((0, 0), (base_length / 2 - (base_length - base_width) / 2, peak1))
           .segment((base_length / 2 - (base_length - base_width) / 2, peak1), (base_length / 2, trough1))
           .segment((base_length / 2, trough1), (base_length / 2, peak2))
           .segment((base_length / 2, peak2), (base_length / 2 + (base_length - base_width) / 2, trough2))
           .segment((base_length / 2 + (base_length - base_width) / 2, trough2), (base_length, peak3))
           .segment((base_length, peak3), (base_length, 0))
           .segment((base_length, 0), (0, 0))
           .finalize())

# Step 2: Extrude the sketched 2D profile to form the 3D object
obj = cq.Workplane('XY').placeSketch(profile).extrude(extrude_length)

# Step 3: Translate the extruded 3D object along the x-axis
obj = obj.translate((translate_x, 0, 0))

# Step 4: Export the resulting 3D object as an STL file
obj.val().exportStl("MCTS.stl")