from cadquery import cq

# Step 1: Create a 2D sketch of a square with an outer length of 1.5 units and an outer width of 1.5 units.
outer_length = 1.5
outer_width = 1.5
inner_padding = 0.17649
extrusion_height = 0.00265

# Create the outer square sketch
outer_square = cq.Workplane("XY").rect(outer_length, outer_width)

# Step 2: Create an inner square sketch with a length and width reduced by twice the inside padding from the outer square dimensions.
inner_length = outer_length - 2 * inner_padding
inner_width = outer_width - 2 * inner_padding
inner_square = cq.Workplane("XY").rect(inner_length, inner_width)

# Step 3: Extrude the outer square sketch and subtract the inner square sketch to create the frame with the specified extrusion height and inside padding.
frame = (outer_square.extrude(extrusion_height) - inner_square.extrude(extrusion_height))

# Save the output as an STL file
result = frame.val()
result.exportStl("MCTS.stl")