import cadquery as cq

# Rectangle base parameters
rect_height = 0.5
rect_width = 0.75
depth = 0.25

# Square cutout parameters
cutout_size = 0.25

# The center of the rectangle is at (0,0)
# The top edge of the rectangle is at y = rect_height/2
# The square's center should be at x=0, y=rect_height/2 - cutout_size/2
cutout_center_x = 0
cutout_center_y = rect_height/2 - cutout_size/2

# Start with the rectangle, extrude, then cut the square
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(depth)
    .faces('>Z')
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-depth)
)

# Export as STL
result.val().exportStl("CoT.stl")
