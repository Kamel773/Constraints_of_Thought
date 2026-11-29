import cadquery as cq

rect_length = 0.75
rect_width = 0.664347
trap_height = 0.374227
trap_base_long = 0.562673
trap_base_short = 0.280836

# Compute coordinates
y0 = -rect_width / 2
y1 = y0 - trap_height
# Bottom edge of rectangle is at y0
# Start from upper left of rectangle and go clockwise:
pts = [
    (-rect_length/2, rect_width/2),             # upper left
    (rect_length/2, rect_width/2),              # upper right
    (rect_length/2, y0),                        # lower right
    (trap_base_long/2, y0),                     # trap right base
    (trap_base_short/2, y1),                    # trap right tip
    (-trap_base_short/2, y1),                   # trap left tip
    (-trap_base_long/2, y0),                    # trap left base
    (-rect_length/2, y0),                       # lower left
    (-rect_length/2, rect_width/2)              # close loop
]

result = cq.Workplane('XY').polyline(pts).close().extrude(3)  # Use a positive thickness for extrusion
result.val().exportStl('CoV.stl')