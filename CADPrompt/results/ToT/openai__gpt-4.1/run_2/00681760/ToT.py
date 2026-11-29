import cadquery as cq

# Dimensions
rect_length = 0.525  # length (X direction)
rect_width = 0.75    # width (Y direction)
rect_height = 0.1125 # height (Z direction)
trap_long_base = rect_length  # same as rectangle length
trap_short_base = 0.3         # shorter base
trap_height = rect_height     # same as rectangle height

# Create the base rectangle block
base = cq.Workplane("XY").box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Trapezium sketch construction (drawn on the +Z face of the rectangle)
# The longer base is at the bottom and matches the rectangle's length
# The shorter base is attached to one long edge of the rectangle (e.g., the 'top' edge in +Y)
# Coordinates (2D):
# Bottom-left: (-trap_long_base/2, 0)
# Bottom-right: ( trap_long_base/2, 0)
# Top-right:    ( trap_short_base/2, trap_height)
# Top-left:     (-trap_short_base/2, trap_height)

# The trapezium needs to be placed such that its shorter base sits on the rectangle's top (+Y) edge,
# flush with the rectangle's top face (+Z)
# We'll sketch this on the +Z face, then extrude in the +Y direction

# The trapezium's bottom (long base) aligns with the rectangle's top face, offset in Y to sit on the +Y edge
trap_offset_y = rect_width/2  # Move it to the +Y edge

# Create the trapezium as a workplane on the top face, shifted to +Y edge
trapezium_sketch = (
    cq.Workplane("XY")
    .transformed(offset=(0, trap_offset_y, rect_height))
    .polyline([
        (-trap_long_base/2, 0),
        ( trap_long_base/2, 0),
        ( trap_short_base/2, trap_height),
        (-trap_short_base/2, trap_height),
        (-trap_long_base/2, 0),
    ])
    .close()
)

# Extrude the trapezium sketch by the rectangle's width (same as the base), in -Y direction to cover the block
trapezium_3d = trapezium_sketch.extrude(-rect_width)

# Position the trapezium so its extruded volume aligns with the rectangle
# Since we extruded -rect_width from +Y edge, it will sit exactly atop the rectangle

# Union the two solids
tot = base.union(trapezium_3d)

# Export to STL
tot.val().exportStl("ToT.stl")