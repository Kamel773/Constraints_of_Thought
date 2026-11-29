import cadquery as cq

# Dimensions
length1 = 0.75   # base step length
length2 = 0.75 - 0.25  # second step length
length3 = 0.75 - 0.25*2  # third step length
width = 0.5
height = 0.25  # height per step

# Create the side profile as a closed polyline
pts = [
    (0, 0),  # start base front left
    (length1, 0),  # base front right
    (length1, height),  # up to second step
    (length2, height),
    (length2, height*2),  # up to third step
    (length3, height*2),
    (length3, height*3),  # top back left
    (0, height*3),
    (0, 0)  # close profile
]

# Make a 2D wire from the points
profile = cq.Workplane("XY").polyline(pts).close()

# Extrude the profile to the width to create the 3D pedestal
pedestal = profile.extrude(width)

# Move the object to the specified position
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Export as STL
pedestal.val().exportStl("ToT.stl")