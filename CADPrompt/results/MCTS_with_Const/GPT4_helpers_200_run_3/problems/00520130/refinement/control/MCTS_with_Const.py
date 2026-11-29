import cadquery as cq

# Dimensions
length = 1.05
width = 0.375
height = 0.9
side_length = 0.6
side_width = 0.15
side_height = 0.9

# Base rectangle (main body)
base = cq.Workplane("XY").box(length, width, height)

# Calculate Y offset for side rectangles to center them vertically on the sides
# Both side grooves are centered in Y and Z on the left/right faces

def add_side_boss(wp, direction):
    # direction: -1 for left (<X), +1 for right (>X)
    x_offset = direction * (length / 2)
    y_offset = 0
    z_offset = 0
    # Move workplane to the side face
    side_wp = wp.workplane(offset=x_offset)
    # Center the side rectangle on the YZ of the face
    return side_wp.center(0, 0).rect(side_width, side_length, centered=True).extrude(direction * side_width)

# Add left boss (to <X face, extrude negative X)
with_left = add_side_boss(base, -1)

# Add right boss (to >X face, extrude positive X)
with_both = add_side_boss(with_left, +1)

result = with_both
result.val().exportStl("MCTS_with_Const.stl")
