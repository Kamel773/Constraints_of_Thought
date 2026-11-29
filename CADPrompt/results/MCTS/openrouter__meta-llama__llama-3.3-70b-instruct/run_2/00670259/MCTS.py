from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.06 meters and a width of 0.06 meters,
# considering the inside padding to determine the outer dimensions.
outer_length = 0.06  # meters
outer_width = 0.06  # meters
padding = 0.0045  # meters
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Step 2: Extrude the sketch to a height of 0.75 meters to create the rectangular pipe's outer shape.
height = 0.75  # meters
result = (cq.Workplane("XY")
            .rect(outer_length, outer_width)
            .extrude(height)
            )

# Step 3: Cut out the inner rectangular shape from the extruded outer shape,
# with the inner shape's dimensions reduced by 0.0045 meters on all sides to create the inside padding.
result = (result
            .faces("+Z")  # select the top face
            .rect(inner_length, inner_width)
            .cutThruAll()
            )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")