import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362
cut_length = length / 4
cut_height = height * 0.75

# Create the base rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Position the cut-out on the right side
# The base prism is centered at (0,0,0)
# The right face is at x = length/2
# The cutout should be centered in Y, and sit on the bottom face (Z = -height/2)
# So, the center of the cutout is at:
# x = (length/2) - (cut_length/2)
# y = 0
# z = (-height/2) + (cut_height/2)

cutout = (
    cq.Workplane("XY")
    .box(cut_length, width, cut_height)
    .translate(( (length/2) - (cut_length/2), 0, (-height/2) + (cut_height/2) ))
)

# Subtract the cutout from the main body
result = result.cut(cutout)

# Export as STL
result.val().exportStl("CoT_RS.stl")
