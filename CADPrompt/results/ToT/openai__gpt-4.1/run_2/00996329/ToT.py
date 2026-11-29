import cadquery as cq

# Dimensions (in units)
width = 0.333333
height = 0.083333
length = 0.666667  # 0.75 - height

# Create an L-shaped 2D profile (sketch)
# The 'L' will have two legs: vertical (height x width) and horizontal (width x length)
l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, height)
    .lineTo(width, height)
    .lineTo(width, width)
    .lineTo(length, width)
    .lineTo(length, 0)
    .close()
)

# Extrude the 2D profile to give the bracket some thickness (use width as thickness)
bracket = l_profile.extrude(width)

# Save as STL
bracket.val().exportStl("ToT.stl")