import cadquery as cq

# Step 1: Define dimensions
base_length = 1.49593
top_length = 0.910569
face_height = 0.382114
prism_width = 0.589754
x_shift = 0.026423

# Calculate x coordinates for the four corners (bottom left, bottom right, top right, top left)
half_base = base_length / 2
half_top = top_length / 2
half_height = face_height / 2

# Coordinates (centered at origin before shift)
pts = [
    (-half_base, -half_height),  # Bottom left
    ( half_base, -half_height),  # Bottom right
    ( half_top,  half_height),   # Top right
    (-half_top,  half_height)    # Top left
]

# Step 2: Shift all points along x-axis by x_shift
pts_shifted = [ (x + x_shift, y) for (x, y) in pts ]

# Step 3: Create the trapezoidal face and extrude symmetrically along Y
trapezoid_face = (
    cq.Workplane('XY')
      .polyline(pts_shifted)
      .close()
)

# Correct usage: use direction instead of dir, or use .workplane(..., origin, normal) to orient
# CQ extrude takes 'direction' as the kwarg or you can use .extrude(amount, both=True, ...)
# However, for directional extrusion, use the 'direction' kwarg (not 'dir')
# The default direction extrudes along the workplane normal (Z+). So to extrude along Y, change to XZ plane

# Easiest fix: Make the 2D sketch on the XZ plane, so extrusion is along Y, then the extrusion will be along Y
prism = (
    cq.Workplane('XZ')
      .polyline(pts_shifted)
      .close()
      .extrude(prism_width, both=True)
)

# Export the solid
prism.val().exportStl("Const.stl")