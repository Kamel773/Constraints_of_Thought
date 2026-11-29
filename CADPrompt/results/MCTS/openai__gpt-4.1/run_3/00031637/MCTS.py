import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362
cutout_length = length / 4  # 0.206758
cutout_height = height * 0.75  # 0.186082

# 1. Create the main rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))  # base at Z=0
)

# 2. On the right face (X = +length/2), sketch the cutout rectangle
# The rectangle is positioned at the bottom edge and fills the full width
# So, its lower edge is at Y = -width/2, Z = 0

# 3. Cut the rectangle into the prism to a depth of cutout_height
result = (
    result.faces("+X")
    .workplane(centerOption="CenterOfMass")
    .center(0, -width/2 + width/2)  # Y: center at 0
    .rect(cutout_length, width, centered=(False, True))
    .extrude(-cutout_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")