import cadquery as cq

# Parameters
square_side = 0.32592
extrude_height = 0.023387

# 1. Draw the square and triangle in a single sketch
sketch = (
    cq.Sketch()
    # Draw the square
    .polygon([
        (0, 0),
        (square_side, 0),
        (square_side, square_side),
        (0, square_side),
    ])
    # Draw the right triangle above the square
    .polygon([
        (0, square_side),
        (square_side, square_side),
        (0, square_side + square_side),
    ])
)

# 2. Extrude the sketch
solid = cq.Workplane("XY").placeSketch(sketch).extrude(extrude_height)

# 3. Export
solid.val().exportStl("Const.stl")