import cadquery as cq

# Rectangle parameters
length = 0.051687  # shorter edge
width = 0.120604  # longer edge
extrude_height = 0.75

# Trapezium parameters
trap_base = length  # base attached to rectangle
trap_top = 0.02    # top base of trapezium (arbitrary, but smaller than base)
trap_height = 0.025  # height of trapezium

# Start a 2D sketch for the rectangle
sketch = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Calculate the position of the rectangle's top edge (where trapezium will be attached)
# Let's attach trapezium to the rectangle's top edge (centered along the width)

# Rectangle top edge center y coordinate:
rect_top_y = width / 2

# Trapezium base will be on y = rect_top_y
# Trapezium top will be at y = rect_top_y + trap_height
trap_center_x = 0  # Centered on the rectangle

# Trapezium points
trap_p1 = (trap_center_x - trap_base/2, rect_top_y)                # Left base
trap_p2 = (trap_center_x + trap_base/2, rect_top_y)                # Right base
trap_p3 = (trap_center_x + trap_top/2, rect_top_y + trap_height)   # Right top
trap_p4 = (trap_center_x - trap_top/2, rect_top_y + trap_height)   # Left top
trap_points = [trap_p1, trap_p2, trap_p3, trap_p4]

# Add trapezium to the rectangle sketch
sketch = sketch.polyline(trap_points).close()

# Extrude the combined shape
solid = sketch.extrude(extrude_height)

# Export to STL
solid.val().exportStl("ToT.stl")