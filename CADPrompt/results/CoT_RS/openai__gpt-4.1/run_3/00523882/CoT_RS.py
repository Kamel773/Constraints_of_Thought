import cadquery as cq

# --- Parameters for first trapezoidal prism ---
base1 = 1.11043      # Bottom length
top1 = 0.55953      # Top length
height1 = 0.625913   # Height of the trapezoid
width1 = 1.0011      # Extrusion distance

# --- Parameters for second trapezoidal prism ---
base2 = 1.27908      # Bottom length
top2 = 0.619642     # Top length
height2 = 0.75       # Height of the trapezoid
width2 = 0.201835    # Extrusion distance

# --- Helper function to create right trapezoid wire (long base at y=0, short base at y=height) ---
def make_right_trapezoid(base, top, height):
    dx = (base - top)  # x offset so that right side is vertical
    pts = [
        (0, 0),                 # Left-bottom
        (base, 0),              # Right-bottom
        (top + dx, height),     # Right-top
        (dx, height),           # Left-top
        (0, 0)                  # Close
    ]
    return cq.Workplane("XY").polyline(pts).close()

# --- Create first prism ---
trapezoid1 = make_right_trapezoid(base1, top1, height1).extrude(width1)

# --- Create second prism (in its local coordinates) ---
trapezoid2 = make_right_trapezoid(base2, top2, height2).extrude(width2)

# --- Position second prism to attach to the right side of the first prism ---
# The right face of first prism is at x=base1 (at y=0) to x=top1+(base1-top1) (at y=height1)
# We'll attach the left face of the second prism to the right face of the first.
# Since the second prism is taller and longer, we align their bottom (y=0) and right sides (x direction), and shift the second prism along x so that its left face coincides with the right face of the first prism at y=0.

# Calculate the offset for alignment at y=0:
# For first prism: right edge at y=0 is x=base1
# For second prism: left edge at y=0 is x=0
# So, we need to move the second prism by x=base1

# Along y: align bottoms (both at y=0)
# Along z: extrusions - the first is extruded along Z by width1, the second by width2
# We'll place the second prism so that its extrusion is centered on the first's width (or, for simplicity, aligned at z=0)

# Optionally, rotate the second prism to match the orientation if needed (here, they both are right trapezoids, so no rotation needed unless otherwise visually specified)

# Place second prism next to first prism
trapezoid2_aligned = trapezoid2.translate((base1, 0, 0))

# --- Combine the two solids ---
assembly = trapezoid1.union(trapezoid2_aligned)

# --- Export as STL ---
assembly.val().exportStl("CoT_RS.stl")
