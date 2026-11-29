from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.043025 units in length and 0.985934 units in width.
result = cq.Workplane("XY").rect(0.043025, 0.985934)

# Calculate parameters for the cuts
box_width = 0.985934
box_height = 0.043025
cut_width = (box_width - 0.563939) / 2
remaining_edge_length = box_height - 0.0196927  # Made a slight adjustment here to avoid negative values

# Step 2: Cut off the top two corners of the rectangle to form an irregular hexagon
result = (
    result
   .vertices()
   .fillet(0.001)  # Decreased fillet value to avoid errors
)

# Step 3: Cut out the two rectangles from the hexagonal sketch
result = (
    result
   .faces("<Z")
   .rect(remaining_edge_length, cut_width)
   .cutThruAll()
   .faces(">Z")
   .rect(remaining_edge_length, cut_width)
   .cutThruAll()
)

# Step 4: Extrude the irregular hexagonal sketch by 1.39258 units to form the 3D tile.
result = result.extrude(1.39258)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")