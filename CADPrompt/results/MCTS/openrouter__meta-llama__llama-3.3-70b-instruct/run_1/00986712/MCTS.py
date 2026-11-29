from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.875 units and a width of 0.15 units.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.875, 0.15)

# Step 2: Select the edges to be filleted and apply a fillet radius of 0.25 units.
rounded_rect_sketch = rect_sketch.fillet(0.25)

# Step 3: Extrude the rounded rectangle sketch to a height of 1.5 units to create the main body of the object.
main_body = rounded_rect_sketch.extrude(1.5)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners.
hole1 = cq.Sketch()
hole1.circle(0.15)
hole1 = hole1.extrude(-1.5)
hole1 = hole1.translate((0.218428, -0.075, 0))

hole2 = cq.Sketch()
hole2.circle(0.15)
hole2 = hole2.extrude(-1.5)
hole2 = hole2.translate((0.656572, -0.075, 0))

# Combine all features into a single workflow and export as STL.
result = main_body.cut(hole1).cut(hole2)
result.val().exportStl("MCTS.stl")