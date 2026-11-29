import cadquery as cq

# Step 1: Define main prism dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Step 2: Define cutout dimensions
cutout_length = length / 4  # 0.26491
cutout_width = width        # 0.56859
cutout_height = height * 0.75  # 0.197715

# Step 3: Build main prism
main_prism = cq.Workplane("XY").box(length, width, height)

# Step 4: Position the cutout
# The main prism is centered at (0,0,0). Its right face in X is at +length/2.
# The cutout is to be flush with this right face, aligned in Y (width), and at the bottom in Z.
# So, the cutout's center X = +length/2 - cutout_length/2
# Center Y = 0 (matches main)
# Center Z = -height/2 + cutout_height/2 (bottom aligned)
cutout_center_x = (length / 2) - (cutout_length / 2)
cutout_center_y = 0
cutout_center_z = (-height / 2) + (cutout_height / 2)

cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cutout_length, cutout_width, cutout_height)
)

# Step 5: Subtract cutout from main prism
final_object = main_prism.cut(cutout)

# Export STL
final_object.val().exportStl("Const.stl")