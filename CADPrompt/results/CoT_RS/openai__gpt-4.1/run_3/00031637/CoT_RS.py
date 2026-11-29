import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4  # 0.26491
cut_width = width        # 0.56859
cut_height = height * 0.75  # 0.197715

# Build the main rectangular prism
main = cq.Workplane("XY").box(length, width, height)

# Position the cut-out: align it to the right face, bottom, and centered in width
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(length/2 - cut_length/2, 0, -height/2 + cut_height/2))
    .box(cut_length, cut_width, cut_height)
)

# Cut the smaller prism from the main body
result = main.cut(cutout)

# Export to STL
result.val().exportStl("CoT_RS.stl")
