import cadquery as cq

# Dimensions
rect_width = 1.30586
rect_height = 0.616516
tri_height = 1.25576 - rect_height  # Height of triangle above rectangle
corner_cut_base = 0.019678
corner_cut_height = 0.101205
extrude_height = 0.023051

# Start a 2D sketch
sketch = (
    cq.Sketch()
    # Draw rectangle base
    .rect(rect_width, rect_height, mode="s")
    # Draw triangle on top
    .polygon([
        (-rect_width/2, rect_height/2),  # left top of rectangle
        (rect_width/2, rect_height/2),   # right top of rectangle
        (0, rect_height/2 + tri_height)  # apex of triangle
    ], mode="a")  # Use mode="a" (add) to add triangle as a new face
    # Cut bottom-left triangle
    .cut(
        cq.Sketch().polygon([
            (-rect_width/2, -rect_height/2),
            (-rect_width/2 + corner_cut_base, -rect_height/2),
            (-rect_width/2, -rect_height/2 + corner_cut_height)
        ], mode="a")
    )
    # Cut bottom-right triangle
    .cut(
        cq.Sketch().polygon([
            (rect_width/2, -rect_height/2),
            (rect_width/2 - corner_cut_base, -rect_height/2),
            (rect_width/2, -rect_height/2 + corner_cut_height)
        ], mode="a")
    )
)

# Extrude to 3D
plate = sketch.extrude(extrude_height)

# Rotate -90 degrees around Z axis, then translate to target position
plate = (
    plate.rotate((0, 0, 0), (0, 0, 1), -90)
         .translate((0.605354, -0.75, 0))
)

# Export to STL
plate.val().exportStl("CoT.stl")
