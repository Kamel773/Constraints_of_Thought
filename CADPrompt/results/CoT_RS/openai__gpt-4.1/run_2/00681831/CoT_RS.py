import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # top length = base length
trapezium_offset = 0.698688
trapezium_height = diameter - trapezium_offset

# Step 1: Draw the base circle and immediately create a face (solid base, not just a wire)
sketch = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(0.001)    # Create a very thin solid
)

# Step 2: Define trapezium as a wire
trapezium_center_y = diameter / 2 - trapezium_height / 2
half_base = trapezium_base / 2
half_top = trapezium_top / 2
base_y = diameter / 2
# Points: bottom left, bottom right, top right, top left
trapezium_pts = [
    (-half_base, base_y),  # bottom left
    (half_base, base_y),   # bottom right
    (half_top, base_y - trapezium_height),   # top right
    (-half_top, base_y - trapezium_height)   # top left
]

# Step 3: Create the trapezium as a solid to use for cut
# To cut, the operands BOTH need to be solids. Make a thin extrusion of the trapezium face.
trapezium_wire = cq.Workplane("XY").polyline(trapezium_pts).close()
trapezium_solid = trapezium_wire.extrude(0.002)  # Thin solid, should cover the main body's thickness

# Step 4: Cut the trapezium shape from the circle solid. Use cutBlind if trapezium_solid is larger, or directly cut
sketch = sketch.cut(trapezium_solid)

# Step 5: Extrude the result to full width
result = sketch.faces().workplane().extrude(width - 0.001)  # Account for initial thin base

# Step 6: Translate to center appropriately
result = result.translate((0, width / 2, -0.272116))

# Step 7: Export as STL
result.val().exportStl("CoT_RS.stl")
