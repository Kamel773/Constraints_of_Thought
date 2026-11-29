import cadquery as cq

# Step 1: Define the side length for the square base
square_side = 0.32592
extrude_height = 0.023387

# Step 2: Start a new sketch on the XY plane
sketch = cq.Workplane("XY")

# Step 3: Draw the square (bottom left at (0,0))
sketch = sketch.polyline([
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side),
    (0, 0)
])

# Step 4: Draw the right triangle attached to the top edge (right angle at left endpoint)
# Triangle vertices: (0, square_side) (right angle), (square_side, square_side), (0, square_side + square_side)
sketch = sketch.polyline([
    (0, square_side),
    (square_side, square_side),
    (0, square_side + square_side),
    (0, square_side)  # close triangle
])

# Step 5: Close the profile to ensure it's a single wire
profile = sketch.close()

# Step 6: Extrude the profile
solid = profile.extrude(extrude_height)

# Export to STL
solid.val().exportStl("Const.stl")