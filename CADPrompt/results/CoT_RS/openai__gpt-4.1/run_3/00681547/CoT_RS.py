import cadquery as cq

# Define dimensions
length = 0.043025  # along X (height of box)
width = 0.985934   # along Y (width of box)
extrude_height = 1.39258

# Calculate trims
# Remaining top edge length = height - 1.19693
remaining_top_edge = length - 1.19693
# Each cut on Y is half the difference between box width and 0.563939
cut_width_each = (width - 0.563939) / 2

# Rectangle corners: (0,0), (width,0), (width,length), (0,length)
# Trim top two corners: move in from (0,length) and (width,length)
# So, top left cut moves in cut_width_each from Y=0, and down by 'cut_height' from X=length
# But since remaining_top_edge is negative, the cuts completely remove the top edge and overlap.
# To handle this, let's ensure the shape construction is robust:

# Calculate top edge Y positions
y0 = 0
y1 = cut_width_each
y2 = width - cut_width_each
y3 = width

# Calculate top edge X position (height)
x_top = length
# Bottom edge X position
x_bot = 0

# The two top edge points are at (y1, x_top) and (y2, x_top)
# The two cut lines run from (y0, x_bot) up to (y1, x_top), and (y3, x_bot) up to (y2, x_top)

# Define the six points of the irregular hexagon (clockwise from bottom left):
pts = [
    (y0, x_bot),              # Bottom left
    (y3, x_bot),              # Bottom right
    (y2, x_top),              # Top right after cut
    (y1, x_top),              # Top left after cut
    (y0, x_bot),              # Closing the loop
]
# Actually, to form the correct hexagon, we need to include the cut lines as separate points:
pts = [
    (y0, x_bot),              # 0: Bottom left
    (y3, x_bot),              # 1: Bottom right
    (y3, x_top),              # 2: Top right corner
    (y2, x_top),              # 3: Top right inner (after cut)
    (y1, x_top),              # 4: Top left inner (after cut)
    (y0, x_top),              # 5: Top left corner
]

# But (y3, x_top) and (y0, x_top) are the original rectangle's top corners, which are now cut off,
# so the correct order is:
poly_pts = [
    (y0, x_bot),              # 0: Bottom left
    (y3, x_bot),              # 1: Bottom right
    (y2, x_top),              # 2: Top right after cut
    (y1, x_top),              # 3: Top left after cut
]

# Build the 2D profile
result = (
    cq.Workplane("XY")
    .polyline(poly_pts + [poly_pts[0]])
    .close()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")