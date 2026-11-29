import cadquery as cq

# Parameters
dx = 0.525        # Rectangle length (X direction)
dy = 0.75         # Rectangle width (Y direction)
dz = 0.1125       # Rectangle and trapezium height (Z direction)
trapezium_base_long = dx
trapezium_base_short = 0.3
trapezium_height = dz

# Create the base block (rectangle)
block = cq.Workplane('XY').box(dx, dy, dz, centered=(True, True, False))

# Create the isosceles trapezium profile (sketched in the XZ plane)
# Place the shorter base at Z=dz (top of the block), centered along X
# The longer base aligns with the rectangle's length (centered along X at Z=dz+trapezium_height)
trapezium_sketch = (
    cq.Workplane('XZ')
    .center(0, dz)  # Move up to the top face of the block
    .polyline([
        (-trapezium_base_short/2, 0),   # Lower left (smaller base)
        ( trapezium_base_short/2, 0),   # Lower right
        ( trapezium_base_long/2, trapezium_height),  # Upper right
        (-trapezium_base_long/2, trapezium_height),  # Upper left
        (-trapezium_base_short/2, 0)    # Close the loop
    ]).close()
)

# Extrude the trapezium profile along Y to form a prism
trapezium_prism = trapezium_sketch.extrude(dy, both=False)

# Position the trapezium so its smaller base is attached to the top front edge of the block
# The block is centered at (0,0,0), and its top face is at Z=dz
# The block extends from Y=-dy/2 to Y=dy/2
# We'll align the prism so its smaller base sits at Z=dz, and its center in Y matches block's center (Y=0)

# Combine the block and the prism
result = block.union(trapezium_prism)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")