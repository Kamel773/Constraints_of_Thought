from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.06 meters and a width of 0.06 meters,
# considering the inside padding to determine the outer dimensions.
length = 0.06  # meters
width = 0.06   # meters
padding = 0.0045  # meters
outer_length = length + 2 * padding
outer_width = width + 2 * padding

# Step 2: Extrude the sketched rectangle to a height of 0.75 meters, creating the outer shape of the long rectangular pipe.
height = 0.75  # meters
result = (cq.Workplane("XY")
           .rect(outer_length, outer_width)
           .extrude(height)
           )

# Step 3: Cut out the inner rectangle from the extruded outer shape, accounting for the 0.0045 meters
# padding on all sides to create the hollow pipe.
inner_length = length
inner_width = width
result = (result
         .faces("+Z")  # Select the top face
         .rect(inner_length, inner_width)
         .cutThruAll()
         )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")