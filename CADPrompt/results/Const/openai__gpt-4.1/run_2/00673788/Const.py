import cadquery as cq

# Parameters
width = 1.5
length = 1.5
height = 0.09375
triangle_leg1 = 1.125   # Along bottom edge (x-axis)
triangle_leg2 = 1.3125  # Along right edge (y-axis)

# 1. Create the square base
square_plate = (
    cq.Workplane("XY")
    .rect(width, length)
    .extrude(height)
)

# 2. Define right triangle for cutout (right angle at bottom-right)
# Triangle vertices:
# A: (1.5, 0)                -- right angle (bottom-right corner)
# B: (1.5 - 1.125, 0)        -- along -x direction
# C: (1.5, 0 + 1.3125)       -- along +y direction
triangle_pts = [
    (width, 0),                          # A
    (width - triangle_leg1, 0),          # B
    (width, triangle_leg2),              # C
]

# 3. Make triangle profile for cutout
triangle_cut = (
    cq.Workplane("XY")
    .polyline(triangle_pts + [triangle_pts[0]])  # close the triangle
    .close()
    .extrude(height)
)

# 4. Subtract the triangle cut from the square plate
result = square_plate.cut(triangle_cut)

# 5. Export as STL
result.val().exportStl("Const.stl")