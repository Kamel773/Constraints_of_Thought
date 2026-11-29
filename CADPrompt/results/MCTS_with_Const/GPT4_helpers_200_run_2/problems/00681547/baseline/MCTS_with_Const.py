import cadquery as cq

# Rectangle dimensions
rect_length = 0.043025  # X dimension
rect_width = 0.985934   # Y dimension

# Hex trim parameters
final_top_length = rect_length - 1.19693  # but will be negative; see below
cut_width = (rect_width - 0.563939) / 2

# Rectangle corners (starting at lower left, CCW):
# (0,0), (rect_width,0), (rect_width,rect_length), (0,rect_length)

# Top corners to cut off:
# The remaining top edge should be (rect_length - 1.19693) units.
# However, this is negative (0.043025 - 1.19693 = -1.153905), which is not possible geometrically.
# But per the instructions, let's interpret the length along Y as 'width', X as 'length'.
# So the rectangle should be width=X=0.985934 (horizontal), length=Y=0.043025 (vertical)
# So let's define:
# Bottom left: (0,0)
# Bottom right: (rect_width,0)
# Top right: (rect_width,rect_length)
# Top left: (0,rect_length)
# The 'top' edge is at Y=rect_length

# The final top edge length is (rect_width - 1.19693)
final_top_edge = rect_width - 1.19693  # This may be negative
# Let's check:
# 0.985934 - 1.19693 = -0.210996
# Negative; perhaps the description assumes a different orientation.
# Let's try swapping width and length.
# If width=0.043025, length=0.985934
# Then final_top_edge = 0.043025 - 1.19693 = -1.153905
# Still negative.
# But the cut width calculation: (width - 0.563939)/2
# For width=0.985934: (0.985934 - 0.563939)/2 = 0.2109975
# For width=0.043025: (0.043025 - 0.563939)/2 = -0.260457
# So, clearly, the larger value is the width.

# Given that the values become negative, perhaps the "height" in the instruction refers to the extrusion height.
# Let's assume the intention is: after cutting off the corners, the remaining top edge is 0.563939 units long.

# Let's proceed to define the hexagon as follows:
# Bottom left: (0,0)
# Bottom right: (rect_width,0)
# Top right: (rect_width-cut_width,rect_length)
# Top edge: from (cut_width,rect_length) to (rect_width-cut_width,rect_length) with length 0.563939
# Top left: (cut_width,rect_length)
# The two upper corners are (0,rect_length-cut_height) and (rect_width,rect_length-cut_height)
# Let's solve for cut_width:
cut_width = (rect_width - 0.563939) / 2

# Now, top left: (cut_width, rect_length)
# Top right: (rect_width - cut_width, rect_length)
# So the top edge is from (cut_width, rect_length) to (rect_width - cut_width, rect_length), length 0.563939

# The upper left cut is from (0, rect_length) to (cut_width, rect_length)
# The upper right cut is from (rect_width, rect_length) to (rect_width - cut_width, rect_length)

# Construct the hexagon as a list of points, CCW starting from (0,0):
pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width, rect_length),  # upper right corner
    (rect_width - cut_width, rect_length),  # after right cut
    (cut_width, rect_length),  # after left cut
    (0, rect_length)  # upper left corner
]

# But for a correct irregular hexagon, we want to remove the upper outer corners.
# So the sequence should be:
# (0,0) -> (rect_width,0) -> (rect_width,rect_length-cut_height) -> (rect_width-cut_width,rect_length) -> (cut_width,rect_length) -> (0,rect_length-cut_height)

# Let's define cut_height: the vertical height from the top edge to the original rectangle's top
# Since the top edge is at y=rect_length, and the cut is a triangle with base cut_width, and vertical height cut_height
# For a right triangle, the cut goes horizontally by cut_width, vertically by cut_height, so the hypotenuse is the cut edge

# But in the description, the cut seems to be horizontal, so let's keep the above approach.

# The actual hexagon points (CCW):
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width - cut_width, rect_length),  # top right after cut
    (cut_width, rect_length),  # top left after cut
]

# To get the correct hexagonal shape, we need to include the corners at (rect_width, rect_length) and (0, rect_length)
# So, full set:
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width, rect_length),  # original top right
    (rect_width - cut_width, rect_length),  # top right after cut
    (cut_width, rect_length),  # top left after cut
    (0, rect_length),  # original top left
]

# But to form the correct irregular hexagon, we should remove the original corners after making the cuts.
# So, let's define:
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width - cut_width, rect_length),  # right cut
    (cut_width, rect_length),  # left cut
]

# But this only gives four points; we need six for a hexagon.
# Actually, the correct sequence is:
# (0,0) -> (rect_width,0) -> (rect_width,rect_length) -> (rect_width - cut_width,rect_length) -> (cut_width,rect_length) -> (0,rect_length)
# But the actual hexagon consists of:
# (0,0), (rect_width,0), (rect_width - cut_width, rect_length), (cut_width, rect_length), (0, rect_length), (cut_width, rect_length)

# It may be easier to define the hexagon as:
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width - cut_width, rect_length),  # top right
    (cut_width, rect_length),  # top left
    (0, rect_length - 0),  # top left point (should be same as (cut_width, rect_length)?)
    (0, 0),  # back to start
]

# Actually, for a correct hexagon after cutting the corners, the sequence is:
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width - cut_width, rect_length),  # top right
    (cut_width, rect_length),  # top left
    (0, rect_length),  # original top left
    (0, 0)  # back to start
]

# But to avoid confusion, let's use the most direct polygon, skipping original top left and top right:
hex_pts = [
    (0, 0),
    (rect_width, 0),
    (rect_width - cut_width, rect_length),
    (cut_width, rect_length)
]

# But this forms a quadrilateral. Let's instead define the six vertices as:
# Bottom left: (0, 0)
# Bottom right: (rect_width, 0)
# Right cut: (rect_width - cut_width, rect_length)
# Top middle: (rect_width/2, rect_length)
# Left cut: (cut_width, rect_length)
# Top left: (0, rect_length)

# But the intent is to remove the TOP TWO CORNERS, so the path should be:
# (0,0), (rect_width,0), (rect_width - cut_width, rect_length), (cut_width, rect_length), (0, rect_length - cut_height), (rect_width, rect_length - cut_height)
# But since the cuts are horizontal, let's use:
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width - cut_width, rect_length),  # top right after cut
    (cut_width, rect_length),  # top left after cut
    (0, rect_length),  # original top left
    (rect_width, rect_length)  # original top right
]

# But the cuts remove the original top left and top right, so the correct set is:
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width - cut_width, rect_length),  # top right after cut
    (cut_width, rect_length),  # top left after cut
    (0, 0)  # back to start
]

# Let's try to define the correct hexagon:
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width, rect_length - cut_width),  # right cut
    (rect_width - cut_width, rect_length),  # top right
    (cut_width, rect_length),  # top left
    (0, rect_length - cut_width)  # left cut
]

# Now, extrude by 1.39258 units
extrude_height = 1.39258

result = cq.Workplane("XY").polyline(hex_pts).close().extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
