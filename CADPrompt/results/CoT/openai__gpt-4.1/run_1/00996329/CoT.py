import cadquery as cq

# Dimensions
width = 0.333333  # width of bracket (X direction)
height = 0.083333  # thickness of bracket (Z direction)
length = 0.666667  # length of bracket (Y direction)

# L-bracket arm thickness (let's use the same as height for a small bracket)
arm_thick = height

# Create the L-shaped 2D profile on the XY plane
l_shape = (
    cq.Workplane("XY")
    .rect(width, arm_thick)  # horizontal arm
    .rect(arm_thick, length)
    .translate(((width - arm_thick)/2, (length - arm_thick)/2, 0))  # shift vertical arm
    .combine()  # union the two rectangles into one profile
)

# Extrude to the desired thickness (height)
bracket = l_shape.extrude(height)

# Export as STL
bracket.val().exportStl("CoT.stl")
