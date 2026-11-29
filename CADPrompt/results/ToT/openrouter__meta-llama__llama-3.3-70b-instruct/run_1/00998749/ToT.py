from cadquery import cq

# Define the dimensions of the box
width = 0.440093
height = 0.143395
depth = 0.143395
wall_width = 0.382387
wall_length = 0.721321
chamfer_radius = 0.017381
wall_height = 0.131228

# Create the base of the box
base = cq.Workplane("XY").rect(width, height).extrude(depth)

# Create the walls of the box
wall = (
    cq.Workplane("XY")
    .rect(width, height)
    .extrude(wall_height)
)

inner_wall = (
    cq.Workplane("XY")
    .rect(wall_width, wall_length)
    .extrude(wall_height)
)

# Create the box with a hole in the top
box = base.faces("+Z").fillet(chamfer_radius).rect(width, height).extrude(wall_height)

# Subtract the inner wall from the outer wall to create the box
box = box.cut(inner_wall)

# Translate the box to the center
box = box.translate((width / 2 - 0.030417, height / 2 - 0.030417 + 0.001564, depth / 2))

# Export the box as an STL file
box.val().exportStl("ToT.stl")