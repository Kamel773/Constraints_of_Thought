import cadquery as cq

# === PARAMETERS ===
# Rectangle base dimensions
rect_length = 0.525  # X direction
rect_width = 0.75    # Y direction
rect_height = 0.1125 # Z direction

# Trapezium dimensions
trap_long_base = rect_length      # X direction, same as rectangle
trap_short_base = 0.3            # X direction
trap_height = rect_height        # Z direction, same as rectangle

# --- Step 1: Create base rectangle ---
# The bottom face of the rectangle will be on the XY plane, centered at the origin for symmetry
base = (
    cq.Workplane("XY")
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)

# --- Step 2: Create isosceles trapezium profile ---
# The trapezium will be sketched in the XZ plane, with its short base attached to the rectangle's long edge
# We'll define the short base at Z=0 (top of rectangle), and the longer base at Z=trap_height (above the rectangle)
# The trapezium is centered in X to match the rectangle
trap_sketch = (
    cq.Workplane("XZ")
    # Move to the bottom left point of the short base (attached to rectangle)
    .workplane(offset=rect_width/2) # Attach to the +Y long edge of the rectangle
    .center(0, rect_height) # Z=rect_height is the top of the rectangle
    # Draw the trapezium profile
    .polyline([
        (-trap_short_base/2, 0),  # left of short base
        (trap_short_base/2, 0),   # right of short base
        (trap_long_base/2, trap_height),   # right of long base (top)
        (-trap_long_base/2, trap_height),  # left of long base (top)
        (-trap_short_base/2, 0)   # close profile
    ])
    .close()
)

# --- Step 3 & 4: Attach and align trapezium ---
# The short base of the trapezium coincides with the +Y long edge of the rectangle, centers aligned
# Already ensured by center(0, rect_height) and workplane(offset=rect_width/2)

# --- Step 5: Create full 2D profile (rectangle + trapezium) and extrude ---
# We'll create a 2D composite by combining the rectangle top face and the trapezium
# The rectangle's top face (in XZ) runs from -rect_length/2 to +rect_length/2 in X, at Z=rect_height
# The trapezium starts at Z=rect_height and extends upward
profile = (
    cq.Workplane("XZ")
    .workplane(offset=rect_width/2)
    # Draw rectangle (top face in XZ at Z=0)
    .rect(rect_length, rect_height)
    # Move to rectangle top (Z=rect_height) for the trapezium
    .workplane(offset=rect_height)
    # Draw the isosceles trapezium profile above the rectangle
    .polyline([
        (-trap_short_base/2, 0),
        (trap_short_base/2, 0),
        (trap_long_base/2, trap_height),
        (-trap_long_base/2, trap_height),
        (-trap_short_base/2, 0)
    ])
    .close()
    # Combine both profiles into one (union)
    .consolidateWires()
)

# However, this approach draws two disconnected wires. Instead, let's use the bottom rectangle and append the trapezium on top,
# then extrude the combined outline along Y.

# Create 2D profile in XZ combining rectangle and trapezium
# We'll build the outline as a single wire:
outline_pts = [
    # Rectangle bottom (at Z=0)
    (-rect_length/2, 0),
    (rect_length/2, 0),
    (rect_length/2, rect_height),
    # Trapezium right short base (at Z=rect_height)
    (trap_short_base/2, rect_height),
    (trap_long_base/2, rect_height + trap_height),
    (-trap_long_base/2, rect_height + trap_height),
    (-trap_short_base/2, rect_height),
    (-rect_length/2, rect_height),
    (-rect_length/2, 0)
]

profile = (
    cq.Workplane("XZ")
    .workplane(offset=rect_width/2)
    .polyline(outline_pts)
    .close()
)

solid = (
    profile
    .extrude(-rect_width)  # Extrude in -Y direction so base sits flush at Y=0
)

# --- Step 6: Centering the solid ---
# Move the solid so its base sits at Z=0, and it's centered in X and Y
# After extrusion, the solid's min Y will be at (rect_width/2 - rect_width) = -rect_width/2
# So, it is already centered in Y
# The base is at Z=0, so no further translation needed
# Center in X (already centered by construction)

# --- Export ---
solid.val().exportStl("Const.stl")