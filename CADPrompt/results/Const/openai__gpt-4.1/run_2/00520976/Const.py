import cadquery as cq

# Step 1: Sketch the base square on the XY-plane
base_size = 0.75
base_square = (
    cq.Workplane('XY')
    .rect(base_size, base_size)
)

# Step 2: Extrude the base square along Z to create the main body
body_height = 0.25
main_body = base_square.extrude(body_height)

# Step 3: Sketch a smaller square on the top-right corner of the base
small_size = 0.15
# The top face is at Z=body_height
# The main body's bottom left is at (-(base_size/2), -(base_size/2)),
# so its top right is at (base_size/2, base_size/2)
small_square_center_x = (base_size/2) - (small_size/2)
small_square_center_y = (base_size/2) - (small_size/2)
small_square_center = (small_square_center_x, small_square_center_y)

# Step 4: Cut (negatively extrude) the small square downwards through the main body
result = (
    main_body
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(small_square_center_x, small_square_center_y)
    .rect(small_size, small_size)
    .cutBlind(-0.5)
)

# Export the result
result.val().exportStl('Const.stl')