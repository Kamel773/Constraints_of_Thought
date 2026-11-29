import cadquery as cq

# Dimensions
length = 1.5      # X
width = 1.2       # Y
height = 0.15     # Z
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033

# Calculate positions of small holes along X
# The small holes are each spaced 0.033 units from the left and right edges, centered along Y
x_left = -length/2 + edge_offset + small_hole_dia/2
x_right = length/2 - edge_offset - small_hole_dia/2
y_center = 0

# Create main prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    # Large central hole
    .faces("+Z").workplane(centerOption='CenterOfMass')
    .hole(large_hole_dia)
    # Left small hole
    .pushPoints([(x_left, y_center)])
    .hole(small_hole_dia)
    # Right small hole
    .pushPoints([(x_right, y_center)])
    .hole(small_hole_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")