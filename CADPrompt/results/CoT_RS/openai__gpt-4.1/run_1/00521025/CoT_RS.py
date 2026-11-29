import cadquery as cq

# Parameters
g_length = 1.0          # Prism length
w_width = 0.1           # Prism width
h_height = 1.25         # Prism height

hole_length = 0.5       # Hole length
hole_width = 0.1        # Hole width (matches prism)
hole_height = 0.075     # Hole height
hole_padding = 0.25     # Distance from bottom of prism to bottom of hole

# Slight extrusion beyond the rectangle (let's extrude +0.01 units for clarity)
prism_extrude = w_width + 0.01

# Create main prism
prism = (
    cq.Workplane("XY")
    .rect(g_length, w_width)
    .extrude(h_height)
)

# Create hole as a rectangular cutout
hole = (
    cq.Workplane("XY")
    .center(0, 0)  # Centered in X and Y
    .rect(hole_length, hole_width)
    .workplane(offset=hole_padding)
    .extrude(hole_height)
)

# Subtract hole from prism
result = prism.cut(hole)

# Slightly translate for better visualization (e.g., move by (1, 1, 0.5))
result = result.translate((1, 1, 0.5))

# Export as STL
result.val().exportStl("CoT_RS.stl")
