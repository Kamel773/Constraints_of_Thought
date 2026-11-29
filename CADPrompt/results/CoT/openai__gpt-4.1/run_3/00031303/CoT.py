import cadquery as cq

# Parameters
rect_length = 0.75  # Along Y (vertical tag length above semicircle)
rect_width = 0.75   # Along X (width of tag)
semi_diam = 0.75    # Diameter of semicircle
thickness = 0.16071 # Extrude height
cutout_diam = semi_diam / 4  # 0.1875

# Start a 2D sketch
result = (
    cq.Workplane("XY")
    # Draw rectangle (tag upper part), bottom edge at y=0, top at y=rect_length
    .rect(rect_width, rect_length)
    # Move to bottom left corner of rectangle
    .moveTo(-rect_width/2, -rect_length/2)
    # Draw semicircle (full arc) counterclockwise from left to right
    .radiusArc((rect_width/2, -rect_length/2), semi_diam/2)
    # Close profile automatically
    .close()
    # Extrude the shape
    .extrude(thickness)
)

# Cut the circular hole at center of the semicircle (center bottom of tag)
hole_center = (0, -rect_length/2)

result = (
    result.faces("<Z").workplane()
    .center(hole_center[0], hole_center[1])
    .hole(cutout_diam, depth=thickness)
)

# Export as STL
result.val().exportStl("CoT.stl")
