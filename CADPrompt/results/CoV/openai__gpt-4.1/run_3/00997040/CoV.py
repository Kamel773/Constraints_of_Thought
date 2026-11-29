import cadquery as cq

# Parameters
total_length = 0.75
width = 0.042
rect_height = 0.0018
sq1 = 0.021
sq2 = 0.0192
extrude_depth = 0.84

# Define points in order, ensuring that all lines have non-zero length
rect_bl = (0, 0)
rect_br = (total_length, 0)
rect_tr = (total_length, rect_height)
rect_tl = (0, rect_height)
sq1_bl = (total_length/2, rect_height)
sq1_tl = (total_length/2, rect_height+sq1)
sq1_tr = (total_length, rect_height+sq1)
sq2_bl = (total_length-sq2, rect_height+sq1)
sq2_tl = (total_length-sq2, rect_height+sq1+sq2)
sq2_tr = (total_length, rect_height+sq1+sq2)

# The correct ordered list of points without duplicates or consecutive identical points
# and avoids zero-length polyline segments
pts = [
    rect_bl,
    rect_br,
    rect_tr,
    sq1_tr,
    sq2_tr,
    sq2_tl,
    sq2_bl,
    sq1_tl,
    sq1_bl,
    rect_tl,
    rect_bl
]

result = cq.Workplane('XY').polyline(pts).close().extrude(extrude_depth)
result.val().exportStl('CoV.stl')