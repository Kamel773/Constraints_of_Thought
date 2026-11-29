from cadquery import cq

# Step 1: Sketch a square with an outer length of 1.5 units and an outer width of 1.5 units.
outer_length = 1.5
outer_width = 1.5
inner_padding = 0.17649
height = 0.00265

# Create a new CadQuery object
result = cq.Workplane("XY").rect(outer_length, outer_width).extrude(height)

# Step 2: Cut out the inner square with the specified inside padding to form the frame.
inner_length = outer_length - 2 * inner_padding
inner_width = outer_width - 2 * inner_padding
result = result.faces("+Z").workplane().rect(inner_length, inner_width).cutThruAll()

# Step 3: The frame is already positioned at the origin (0, 0, 0) by default, so no additional positioning is needed.

# Export the result as an STL file
result.val().exportStl("MCTS.stl")