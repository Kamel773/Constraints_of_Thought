import cadquery as cq

# Parameters
main_length = 0.75   # Length of main body (X direction)
main_height = 0.3    # Height of main body (Y direction)
main_width = 0.015   # Thickness (Z direction)
ext_width = 0.15     # Width of top extension (X direction)
ext_height = main_width  # Height of top extension (Y direction), per spec

# Step 1: Draw the main body rectangle at origin (lower left at (0,0))
sketch = cq.Sketch().rect(main_length, main_height)  # Removed align argument

# Step 2: Draw the top extension rectangle on the top-right of main body
# Its bottom left corner is at (main_length - ext_width, main_height)
extension_pos_x = main_length - ext_width
extension_pos_y = main_height
sketch = sketch.push([(extension_pos_x, extension_pos_y)]).rect(ext_width, ext_height)  # Removed align argument

# Step 3: The sketch is already a union of both rectangles (CQ Sketch does this)

# Step 4: Extrude the 2D L-shaped profile
gbracket = (cq.Workplane("XY")
           .placeSketch(sketch)
           .extrude(main_width))

# Export as STL
gbracket.val().exportStl("Const.stl")