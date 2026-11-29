import cadquery as cq

# Dimensions
length = 0.647727
width = 0.051136
extrude_height = 0.025568
square_length = 0.040483  # Tab length (along long axis)
square_width = width      # Tab width (same as rectangle width)
square_extrude_height = 0.008523

# Create main rectangle (base)
base = (cq.Workplane("XY")
        .center(0, 0)
        .rect(length, width)
        .extrude(extrude_height))

# Calculate tab positions
# The tabs are centered on each short edge, so their centers are at +/- (length/2 + square_length/2) in X
tab_offset_x = (length / 2) + (square_length / 2)
tab_y = 0  # aligned in Y with center

def make_tab(x_sign=1):
    # Place tab on either +X (x_sign=1) or -X (x_sign=-1)
    return (
        cq.Workplane("XY")
        .center(x_sign * tab_offset_x, tab_y)
        .rect(square_length, square_width)
        .extrude(square_extrude_height)
    )

# Create both tabs
left_tab = make_tab(-1)
right_tab = make_tab(1)

# Combine all parts
result = base.union(left_tab).union(right_tab)

# Export to STL
result.val().exportStl("Const.stl")