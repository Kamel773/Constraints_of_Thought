import cadquery as cq

# Dimensions from the description
length = 0.043025  # along Y
width = 0.985934   # along X
extrude_height = 1.39258

# Cut parameters
top_edge_length = length - 1.19693  # Remaining top edge after cuts
cut_width = (width - 0.563939) / 2

# Define the 6 points of the irregular hexagon in the XY plane
# We'll start from bottom left and go counter-clockwise
# Rectangle before cuts: (0,0), (width,0), (width,length), (0,length)
# After cutting top two corners:
p0 = (0, 0)
p1 = (width, 0)
p2 = (width - cut_width, length)
p3 = (cut_width, length)

# The top edge between (cut_width, length) and (width - cut_width, length) is 'top_edge_length' long,
# so let's double-check:
# width - 2*cut_width == 0.563939 (matches the description)

# The side cuts are from (width, length) to (width - cut_width, length), and from (0, length) to (cut_width, length)
n_points = [
    p0,
    p1,
    (width, length - cut_width),
    p2,
    p3,
    (0, length - cut_width)
]

# However, the cuts are described as removing the *top two corners*: so the typical expectation is that
# the top left and top right corners are replaced by points set in from the left and right by cut_width.
# So the correct points are:
p0 = (0, 0)
p1 = (width, 0)
p2 = (width, length - cut_width)
p3 = (width - cut_width, length)
p4 = (cut_width, length)
p5 = (0, length - cut_width)

points = [p0, p1, p2, p3, p4, p5]

# Create the 2D profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT.stl")
