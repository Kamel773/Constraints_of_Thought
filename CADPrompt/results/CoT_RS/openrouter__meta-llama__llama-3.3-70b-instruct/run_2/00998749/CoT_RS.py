from cadquery import cq

# Define the dimensions
width = 0.440093
height = 0.143395
depth = 0.143395
inner_width = 0.382387
inner_length = 0.721321
chamfer_radius = 0.017381
wall_height = 0.131228

# Sketch the base
base = cq.Workplane('XY').rect(width, height).extrude(depth)

# Sketch the walls on the top surface of the base
walls = (
    cq.Workplane('XY')
    .rect(width, height)
    .extrude(wall_height)
    - cq.Workplane('XY').rect(inner_width, inner_length).extrude(wall_height)
)

# Add a small rounded edge or chamfer to the inside corners of the wall
walls = walls.edges('>Z').fillet(chamfer_radius)

# Combine the base and walls to form the open box
box = base.union(walls)

# Adjust the final position of the box by translating it to the center
box = box.translate((width/2 - 0.030417, height/2 - 0.030417 + 0.001564, height/2))

# Save the output as an STL file
box.val().exportStl('CoT_RS.stl')