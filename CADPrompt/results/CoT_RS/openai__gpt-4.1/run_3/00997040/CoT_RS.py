import cadquery as cq

# Dimensions
d_length = 0.75  # length of rectangle
w = 0.042       # width of rectangle
h = 0.0018      # minimal rectangle height (1/20 of width)
sq1 = 0.021     # side of first square (~half width)
sq2 = 0.0192    # side of smaller square above
extrude_depth = 0.84  # extrusion depth (20 * width)

# Calculate key points
rect_left = 0
rect_right = d_length
rect_bottom = 0
rect_top = h
rect_center_x = d_length / 2

# First square (sq1):
sq1_bottom = rect_top  # sits on top of rectangle
sq1_left = rect_center_x - sq1 / 2  # Center sq1 on rectangle
sq1_right = sq1_left + sq1  # right x coord
sq1_top = sq1_bottom + sq1

# Second square (sq2):
sq2_bottom = sq1_top  # sits above first square
sq2_left = rect_center_x - sq2 / 2  # Center sq2 on rectangle
sq2_right = sq2_left + sq2
sq2_top = sq2_bottom + sq2

# Profile points for outer wire:
profile_pts = [
    (rect_left, rect_bottom),              # 0: bottom left of rectangle
    (rect_right, rect_bottom),             # 1: bottom right of rectangle
    (rect_right, rect_top),                # 2: top right of rectangle
    (sq1_right, rect_top),                 # 3: right on rectangle to square
    (sq1_right, sq1_bottom),               # 4: right bottom of sq1 (same as above)
    (sq1_right, sq1_top),                  # 5: top right of sq1
    (sq2_right, sq2_top),                  # 6: top right of sq2
    (sq2_left, sq2_top),                   # 7: top left of sq2
    (sq2_left, sq2_bottom),                # 8: bottom left of sq2
    (sq1_left, sq1_top),                   # 9: top left of sq1
    (sq1_left, sq1_bottom),                #10: bottom left of sq1
    (sq1_left, rect_top),                  #11: left on rectangle to square
    (rect_left, rect_top),                 #12: top left of rectangle
    #(rect_left, rect_bottom)              #13: Do NOT repeat the start point! polyline should not repeat it
]

# Build wire and extrude
result = (
    cq.Workplane("XY")
      .polyline(profile_pts)
      .close()
      .extrude(extrude_depth)
)

# Export
result.val().exportStl("CoT_RS.stl")
