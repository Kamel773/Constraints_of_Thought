import cadquery as cq

# Parameters
tile_length = 0.043025
box_width = 0.985934
extrude_height = 1.39258
remaining_top_edge = tile_length - 1.19693  # (height of the box minus 1.19693)
cut_width = (box_width - 0.563939) / 2

# Sanity check: remaining_top_edge can be negative, so we only keep the base edge if positive

# Start by drawing the rectangle
# Rectangle vertices:
# (0,0), (box_width,0), (box_width, tile_length), (0, tile_length)

# We want to cut the top left and right corners:
# Left cut: from (0, tile_length) inwards by (cut_width, -cut_height)
# Right cut: from (box_width, tile_length) inwards by (-cut_width, -cut_height)
# The remaining top edge runs from (cut_width, tile_length) to (box_width - cut_width, tile_length)

# The cut_height is such that the remaining top edge is of length (tile_length - 1.19693)
# Since the top edge is horizontal, its length is (box_width - 2*cut_width)
# But the description says 'the remaining top edge lengths are equal to the height of the box minus 1.19693 units'
# So, actually, the top edge is shorter vertically (so the cut_height is 1.19693), and the cuts are made downwards by 1.19693 units
# But the rectangle is only 0.043025 tall; so if 1.19693 > tile_length, the top edge will be gone. We'll proceed literally as described.

# At any rate, let's build the polygon step by step:
# Points:
# 1. Bottom left: (0, 0)
# 2. Bottom right: (box_width, 0)
# 3. Top right, after cut: (box_width - cut_width, tile_length)
# 4. After descending cut: (box_width, tile_length - 1.19693)
# 5. After left descending cut: (0, tile_length - 1.19693)
# 6. Top left, after cut: (cut_width, tile_length)

# Let's build the polygon in order:
pts = [
    (0, 0),  # bottom left
    (box_width, 0),  # bottom right
    (box_width - cut_width, tile_length),  # top right after cut
    (box_width, tile_length - 1.19693),  # right descending cut
    (0, tile_length - 1.19693),  # left descending cut
    (cut_width, tile_length),  # top left after cut
]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("CoT.stl")