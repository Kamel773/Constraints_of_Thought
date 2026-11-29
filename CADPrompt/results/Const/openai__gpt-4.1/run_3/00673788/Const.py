import cadquery as cq

# Step 1: Create a square base with specified dimensions to form the main body.
square_width = 1.5
square_height = 1.5
base = cq.Workplane("XY").rect(square_width, square_height)

# Step 2: Extrude the square base to achieve the required thickness.
extrusion_height = 0.09375
base_extruded = base.extrude(extrusion_height)

# Step 3: Define a right triangle at the bottom-right corner to represent the cutout area.
# The right angle is at (1.5, 0)
# Bottom edge: from (1.5-1.125, 0) to (1.5, 0)
# Right edge: from (1.5, 0) to (1.5, 1.5-1.3125)
triangle_pts = [
    (square_width - 1.125, 0),      # (0.375, 0)
    (square_width, 0),              # (1.5, 0)
    (square_width, square_height - 1.3125)  # (1.5, 0.1875)
]
triangle = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
)

# Step 4: Extrude the triangle to match the thickness of the base for a through cut.
triangle_extruded = triangle.extrude(extrusion_height)

# Step 5: Subtract the extruded triangle from the extruded square to form the final part with the corner cutout.
result = base_extruded.cut(triangle_extruded)

# Export to STL
result.val().exportStl("Const.stl")