import cadquery as cq

# Parameters (from constraints)
length = 0.647727
width = 0.051136
height = 0.025568

square_width = width
square_length = length / 16  # 0.040483
square_height = height / 3   # 0.008523

# Step 1: Create the main rectangular base
base = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: Prepare positions for the two square prisms
# Both are centered in the y-direction (width)
# Their bottom face is flush with the top of the base (z=height)
# First square: center_x = -length/2 + square_length/2
# Second square: center_x = +length/2 - square_length/2
square1_center_x = -length/2 + square_length/2
square2_center_x =  length/2 - square_length/2
center_y = 0
bottom_face_z = height

# Step 3: Create the first square prism
square1 = (
    cq.Workplane('XY')
    .transformed(offset=(square1_center_x, center_y, bottom_face_z))
    .box(square_length, square_width, square_height, centered=(True, True, False))
)

# Step 4: Create the second square prism
square2 = (
    cq.Workplane('XY')
    .transformed(offset=(square2_center_x, center_y, bottom_face_z))
    .box(square_length, square_width, square_height, centered=(True, True, False))
)

# Step 5: Combine all parts
result = base.union(square1).union(square2)

# Export to STL
result.val().exportStl("Const.stl")